# FJ-Martinez/Kolibri-1.1-VortiaxFlow-GGUF

## Resumen

Kolibri 1.1 Vortiax Flow GGUF es un empaquetado especializado del modelo Aleph Alpha Bienenelfe 1.1 (antes conocido como Kolibri 1.1), un transformer de mezcla de expertos (MoE) de 75.100 millones de parametros totales y aproximadamente 3.500 millones de parametros activos por token. El autor, FJ-Martinez, redistribuye la cuantizacion IQ2_XXS GSQ-RCO de 2,00 bits por peso (bpw) de Aleph Alpha, reordenando los tensores y anadiendo un predictor de expertos entrenado para permitir la carga bajo demanda desde el SSD de un iPhone.

El modelo resuelve un problema concreto de despliegue en dispositivos: ejecutar un modelo MoE de 75B en un telefono con 12 GB de RAM, donde el conjunto completo de pesos (18,94 GB) no cabe en memoria. La clave es el motor Vortiax Flow, un fork de llama.cpp que mantiene residentes unos 1,9 GB de pesos y una cache de expertos de aproximadamente 4,7 GB, mientras lee del SSD el resto de expertos (unos 12 GB) segun se necesitan. Con este esquema, el modelo alcanza 32 tokens por segundo en un iPhone 18 Pro Max (A20 Pro) en modo completamente offline.

Es relevante ahora porque demuestra una via practica de inferencia MoE en dispositivos con memoria restringida mediante streaming de expertos y prediccion especulativa de expertos, con licencia Apache 2.0 y pesos en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 50 capas (0-1 densas, 2-49 MoE), 384 expertos con 6 activos mas un experto compartido |
| Parametros totales | 75.205.071.320 (~75,1B) |
| Parametros activos | ~3,5B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS GSQ-RCO, 2,00 bpw (sin recuantizar respecto al original) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Kolibri-1.1-IQ2_XXS-GSQ-RCO-2.00bpw-VortiaxFlow.gguf`, 18,94 GB) |
| SHA-256 del archivo | `a94c40cd0c8aeda8c7d5192bbbb7a1f28fa213b6ecea5ca4144874d15fcec546` |
| Motor requerido | Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD) |
| Predictor de expertos | `vx.pred.n1`, 88 MB, modelo ridge por capa (f16) |
| Tamano del repositorio | 19,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 50 capas: las capas 0 y 1 son densas y las capas 2 a 49 son MoE, cada una con 384 expertos enrutados de los que se activan 6 por token, mas un experto compartido. El modelo completo tiene 75,1B de parametros, con ~3,5B activos por token. Los pesos proceden de Aleph Alpha Bienenelfe 1.1 y esta version es una cuantizacion IQ2_XXS GSQ-RCO a 2,00 bpw; no se ha recuantizado, solo se han reordenado los tensores (tensores residentes primero, expertos enrutados `*_exps` al final) y los pesos del router se almacenan en bf16 con valores identicos a los F32 originales.

La innovacion tecnica principal es el predictor de expertos `vx.pred.n1`: un modelo ridge por capa que adivina que expertos usara la capa siguiente para leerlos del SSD antes de que la GPU los pida. Se entreno con 100 conversaciones de chat trazadas sobre este modelo, con su plantilla y muestreo de chat. La tasa de acierto top-6 es del 85,2 % de media, frente al 72,2 % de reutilizar el router; en la transicion de la ultima capa densa a la primera MoE es del 80,6 % frente al 53,8 %. En el iPhone mejoro la generacion en torno a un 2 % y redujo las lecturas de SSD un 12 %. El predictor se aplica tomando la entrada FFN de la capa `l-1`, aplicando `rms_norm(h) * ffn_norm[l]`, multiplicando por la matriz del router transpuesta, sumando el sesgo del router de la capa `l` y tomando el top-6 para prefetch. Se publica tambien por separado en `predictors/` en formatos VPR1 (f16, 92,4 MB) y safetensors (f16, 92,4 MB); el motor lo convierte a q8_0 al cargarlo.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento y generacion de codigo (capacidades heredadas de Bienenelfe 1.1; no se detallan en la informacion disponible).
- Inferencia completamente offline en dispositivos iOS (iPhone), con streaming de expertos desde SSD.
- Decodificacion greedy medida a 32,0 tok/s en iPhone 18 Pro Max con prompts de 56 tokens.
- Prefill por lotes: 93 tok/s con 56 tokens, 251 tok/s con 860 tokens y 573 tok/s con 3.229 tokens (motor v0.2, prefill de capa completa para prompts de 1.024 tokens o mas).
- Salida determinista respecto al camino de streaming plano: las optimizaciones del motor producen el mismo texto token a token.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo gestiona conversaciones multi-turno en aleman e ingles sin conexion, manteniendo ~1,9 GB de pesos residentes y una cache de expertos de ~4,7 GB, con 32 tok/s de generacion en un iPhone 18 Pro Max.
- Chat local con prompts largos: con 573 tok/s de prefill en prompts de 3.229 tokens (motor v0.2), es adecuado para pegar documentos o historiales largos y obtener respuestas en unos 5,6 s hasta el primer token.
- Prototipado de inferencia MoE en dispositivos: sirve como banco de pruebas para investigar streaming de expertos, prefetch y predictores de enrutamiento en hardware movil.
- Aplicaciones de privacidad estricta: al ejecutarse completamente offline, permite procesar texto sensible sin enviar datos a la nube.
- Evaluacion de cuantizacion de 2 bits: util para medir el impacto de IQ2_XXS GSQ-RCO en calidad frente al modelo completo en tareas conversacionales.
- Integracion en apps iOS mediante el motor Vortiax Flow: el fork de llama.cpp detecta los tensores `vx.pred.*` y los usa automaticamente, lo que simplifica el despliegue en produccion movil.
- Uso en escritorio o servidor: no es el caso de uso recomendado con este archivo (requiere Vortiax Flow); para ello debe usarse el GGUF original de Aleph Alpha.

## Benchmarks y rendimiento

Rendimiento medido en iPhone 18 Pro Max (12 GB, A20 Pro), decodificacion greedy, generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 56 tokens | 93 tok/s | 0,6 s | 32,0 tok/s |
| 860 tokens | 251 tok/s | 3,4 s | 30,1 tok/s |
| 3.229 tokens (v0.2) | 573 tok/s | ~5,6 s | 29,0 tok/s |

Predictor de expertos:

| Metrica | Predictor `vx.pred.n1` | Reutilizar router |
|---|---|---|
| Acierto top-6 medio | 85,2 % | 72,2 % |
| Acierto top-6 capa densa a primera MoE | 80,6 % | 53,8 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,9 GB de pesos residentes mas ~4,7 GB de cache de expertos en el iPhone; el resto (~12 GB de ~17 GB de expertos) se lee del SSD bajo demanda. El archivo completo ocupa 18,94 GB.
- GPU recomendadas: iPhone 18 Pro Max con A20 Pro y 12 GB de RAM (unico dispositivo medido). No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: no disponible; el diseno apunta a dispositivos con SSD rapido y memoria limitada, no a GPU de escritorio.
- Opciones de despliegue: Vortiax Flow (obligatorio, fork de llama.cpp con streaming de expertos desde SSD). llama.cpp estandar no es compatible con este archivo por los tensores extra del predictor; para escritorio o servidor debe usarse el GGUF original de Aleph Alpha.
- Latencia y throughput: 32,0 tok/s de generacion y 0,6 s hasta el primer token con prompt de 56 tokens; 29,0 tok/s y ~5,6 s con prompt de 3.229 tokens. La velocidad varia con la longitud del prompt, los ajustes de muestreo y la temperatura del telefono; chats largos consecutivos van mas lentos que un telefono frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri 1.1 Vortiax Flow GGUF (este) | 75,1B totales / ~3,5B activos | No disponible | 32 tok/s en iPhone 18 Pro Max; requiere Vortiax Flow | Apache 2.0 | Hugging Face, 1.333 descargas |
| Aleph Alpha Bienenelfe 1.1 GGUF (original) | 75,1B totales / ~3,5B activos | No disponible | No disponible; compatible con llama.cpp estandar | Apache 2.0 | Hugging Face (modelo base) |
| Aleph Alpha Bienenelfe 1.1 (pesos completos) | 75,1B totales / ~3,5B activos | No disponible | No disponible; mayor calidad que la cuantizacion de 2 bits | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits (IQ2_XXS GSQ-RCO, 2,00 bpw) pierde calidad frente al modelo en precision completa.
- Idiomas limitados a aleman e ingles segun la model card original.
- La velocidad varia con la longitud del prompt, los ajustes de muestreo y la temperatura del dispositivo; conversaciones largas consecutivas rinden menos que un telefono frio.
- Requiere Vortiax Flow: llama.cpp estandar no soporta los tensores extra del predictor. Para escritorio o servidor debe usarse el GGUF original de Aleph Alpha.
- El predictor de expertos se entreno con 100 conversaciones de chat; su tasa de acierto (85,2 % top-6) implica que parte de los expertos se leen del SSD sin prefetch.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y la atribucion a Aleph Alpha como modelo base.
- El archivo tiene 18,94 GB; el despliegue depende de un SSD con lecturas aleatorias rapidas para mantener el throughput.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/Kolibri-1.1-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- GGUF original: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- Web del proyecto: https://vortiax.es
- LinkedIn del autor: https://www.linkedin.com/in/fj-martinez
- X del autor: https://x.com/vortiax
