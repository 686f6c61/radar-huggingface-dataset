# Nanthasit/sakthai-context-7b-128k

## Resumen

Nanthasit/sakthai-context-7b-128k es una ficha de Hugging Face que, pese a su nombre y a estar etiquetada como modelo de generacion de texto, no contiene pesos cargables. Se trata de una receta experimental: un script (`yarn-128k-adapt.py`) y un `config.json` destinados a extender la ventana de contexto de un modelo Qwen2.5-7B-Instruct hasta aproximadamente 128.000 tokens mediante YaRN (Yet another RoPE extensioN).

El autor ha corregido la model card el 25 de diciembre de 2026 para retirar codigo de carga y afirmaciones de calidad que eran incorrectas. El modelo resultante de ese experimento nunca se publico ni se evaluo; los pesos completos ocuparian unos 15 GB. La relevancia de esta ficha es, por tanto, documental: sirve como referencia de una receta de extension de contexto y como advertencia sobre fichas etiquetadas como modelos que no lo son.

La ficha apunta a alternativas del propio autor para casos reales: SakThai 3B v8.1 para tool calling y Qwen3-4B-Instruct-2507 para textos largos, que ya soporta 262.144 tokens sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la receta se aplica sobre Qwen2.5-7B-Instruct, transformer decoder-only con RoPE) |
| Parametros totales | No disponible como pesos publicados; el modelo base Qwen2.5-7B-Instruct tiene 7.000 millones aproximadamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Objetivo del experimento: aproximadamente 128.000 tokens mediante YaRN; no verificado ni publicado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos; solo script Python y `config.json` |

## Arquitectura y entrenamiento

La ficha no contiene un modelo entrenado, sino una receta para modificar los parametros de posicion (RoPE) de Qwen2.5-7B-Instruct con la tecnica YaRN, con el objetivo declarado de llevar la ventana de contexto hasta unos 128.000 tokens. Los dos archivos publicados son `yarn-128k-adapt.py`, que aplica el ajuste de posiciones, y `config.json`, con la configuracion usada en el experimento.

No se publica informacion sobre datos de entrenamiento adicional, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. El autor indica explicitamente que el modelo modificado nunca se publico ni se puntuo, y que los pesos completos requeririan aproximadamente 15 GB. El modelo predecesor mencionado, sakthai-context-7b-merged, obtiene solo un 0,6 % en llamadas a herramientas de BFCL v3, lo que el propio autor senala como motivo para no usarlo en ese caso.

## Capacidades

- La ficha no permite ejecutar inferencia: no contiene pesos.
- El script puede aplicarse sobre Qwen2.5-7B-Instruct para ajustar la configuracion de RoPE con YaRN.
- Capacidades teoricas del base model (no verificadas tras el ajuste): generacion de texto, razonamiento, codigo, matematicas y tool calling de Qwen2.5-7B-Instruct.
- Ventana de contexto extendida a ~128.000 tokens: objetivo del experimento, sin verificar.
- Soporte multilingue: no disponible; la ficha declara solo ingles.
- Capacidades de agente o razonamiento multi-paso: no evaluadas; el predecesor obtiene 0,6 % en BFCL v3.

## Casos de uso

- Referencia para ingenieria de contexto largo: usar `yarn-128k-adapt.py` y `config.json` como plantilla para reproducir la extension YaRN sobre Qwen2.5-7B-Instruct en un entorno propio.
- Comparacion de tecnicas de extension de contexto: servir como ejemplo documentado de YaRN sobre un modelo de 7B, para contrastar con alternativas nativas como Qwen3-4B-Instruct-2507 (262.144 tokens).
- Auditoria de fichas de Hugging Face: caso practico de una ficha con etiquetas de modelo que en realidad solo contiene una receta, util para revisar pipelines de descubrimiento de modelos.
- Base para experimentos academicos de adaptacion de RoPE: el `config.json` permite inspeccionar los hiperparametros del experimento sin necesidad de pesos.
- Punto de partida para fine-tuning propio: si se dispone de Qwen2.5-7B-Instruct y ~15 GB de almacenamiento, se puede aplicar la receta y evaluar localmente.
- Documentacion de buenas practicas en model cards: el propio autor corrigio afirmaciones erroneas, lo que la convierte en un ejemplo de rectificacion transparente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para el modelo modificado en la informacion disponible. La model card indica que el modelo resultante nunca se puntuo.

Unico dato numerico aportado, referido al modelo predecesor:

| Modelo | Benchmark | Resultado |
|---|---|---|
| sakthai-context-7b-merged | BFCL v3 (tool calls) | 0,6 % |

## Requisitos de hardware

- VRAM para inferencia: no disponible para este modelo (no hay pesos). El autor estima aproximadamente 15 GB para los pesos completos del resultado hipotetico.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible; con ~15 GB de pesos en precision completa se requeririan al menos 16-24 GB de VRAM, pero no se ha confirmado.
- Opciones de despliegue: no disponibles; al no haber pesos no se puede cargar con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanthasit/sakthai-context-7b-128k | Sin pesos publicados (base 7B) | ~128k (objetivo) | No evaluado | Apache 2.0 | Solo receta |
| Nanthasit/sakthai-context-7b-merged | 7B (base) | No disponible | 0,6 % BFCL v3 | Apache 2.0 | Pesos publicados por el autor |
| Nanthasit/sakthai-context-3b-merged-v8.1 | 3B (base) | No disponible | Recomendado por el autor para tool calling | Apaches 2.0 segun ficha del autor | Pesos publicados |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 | No disponible en la info | Apache 2.0 | Pesos publicados |

## Limitaciones y advertencias

- La ficha no contiene pesos: no se puede cargar ni ejecutar como modelo, pese a las etiquetas `text-generation` y `transformers`.
- El experimento de extension a ~128k nunca se publico ni se evaluo; no hay evidencia de que funcione correctamente.
- El modelo predecesor obtiene un 0,6 % en BFCL v3, lo que lo hace inadecuado para tool calling.
- Existe historial de informacion erronea en la ficha: la version anterior mostraba codigo de carga y afirmaciones de calidad incorrectas, corregidas el 25 de diciembre de 2026.
- Idioma: solo se declara ingles; no hay datos sobre comportamiento en castellano.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado para el modelo extendido.
- Licencia Apache 2.0: permite uso comercial, pero al no haber pesos la cuestion es teorica.
- Uso en produccion: no recomendado; el propio autor sugiere SakThai 3B v8.1 para tool calling y Qwen3-4B-Instruct-2507 para textos largos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-128k
- Modelo predecesor: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- SakThai 3B v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Alternativa para contexto largo: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
