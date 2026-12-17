# FJ-Martinez/medgemma-2-26B-A4B-it-VortiaxFlow-GGUF

## Resumen

MedGemma 2 26B-A4B-it-VortiaxFlow-GGUF es un empaquetado derivado de MedGemma 2 26B-A4B-it, el modelo medico de Google basado en Gemma 4 con arquitectura MoE (aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos). El autor, FJ-Martinez, parte de la cuantizacion UD-IQ2_XXS de Unsloth y la reordena para Vortiax Flow, un fork de llama.cpp que transmite los expertos MoE desde el SSD del dispositivo, pensado para ejecucion en iPhone y portatiles con memoria unificada limitada.

El modelo mantiene los valores de los pesos originales (no se ha recuantizado) pero anade dos cambios: un layout reordenado con los tensores residentes primero y los expertos enrutados al final, y una cabeza de salida podada (`output.kept`, 166.797 de 262.144 tokens) que reduce el coste de decodificacion. Tambien incorpora cuatro predictores aprendidos de expertos dentro del propio GGUF, entrenados sobre 240 conversaciones, que permiten precargar los expertos de las capas siguientes.

Es relevante porque demuestra inferencia MoE de un modelo medico de 26B en un telefono con 12 GB de RAM a 32,3 tok/s de generacion, algo inviable con las tecnicas habituales de ejecucion en memoria. Su uso esta restringido por los Health AI Developer Foundations Terms of Use de Google y no esta destinado a diagnostico ni tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 MoE: 30 capas, todas MoE (128 expertos, 8 activos, mas un MLP denso); 25 capas de atencion con ventana deslizante y 5 globales |
| Parametros totales | ~26B (25.750.421.970 en metadatos del Hub) |
| Parametros activos | ~4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_XXS (Unsloth Dynamic, sin recuantizar) |
| Idiomas soportados | no disponible (cabeza podada: solo escritura latina por defecto) |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | GGUF (10,22 GB; SHA-256 `5fea8d2accd1fca0677204312f232c862829cd75cce99b5c5f802283374d92c7`) |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 26B-A4B-it de Google, un Gemma 4 26B-A4B con entrenamiento adicional sobre texto medico. La arquitectura es un transformer MoE con 30 capas, todas MoE, cada una con 128 expertos y 8 activos mas un MLP denso. La atencion combina 25 capas de ventana deslizante y 5 capas de atencion global. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Las modificaciones de esta ficha son de empaquetado, no de pesos: reordenacion de tensores (residentes primero, expertos enrutados al final), poda de la cabeza de salida a 166.797 tokens (escritura latina, ASCII, simbolos, puntuacion, emoji, 256 tokens de byte y tokens especiales; la cabeza completa sigue en el fichero con `LLAMA_VOCAB_FULL_HEAD=1`) y cuatro predictores aprendidos de expertos (`vx.pred.n1`, `vx.pred.n2`, `vx.pred.l0`, `vx.pred.token`) entrenados sobre 240 conversaciones (190 generales, 50 medicas) con el formato de chat de Gemma 4. Las tasas de acierto top-8 en el split de test son 85,4 % para la capa siguiente, 82,1 % para dos capas adelante, 77,5 / 66,8 / 67,4 % para las capas 0-2 del siguiente token desde la capa 28, y 82,3 / 71,1 / 72,2 % con el embedding del token muestreado. Los mismos predictores se distribuyen en `predictors/` como VPR1/VPT1 y como safetensors F16.

## Capacidades

- Generacion de texto conversacional en dominio medico (pipeline `text-generation`).
- Razonamiento y respuesta a preguntas medicas de caracter general, segun el modelo base; no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la cabeza podada limita la salida por defecto a escritura latina.
- Capacidad especial de despliegue: streaming de expertos MoE desde SSD mediante Vortiax Flow, con predictores de expertos para precarga.
- Modo texto unicamente (no se menciona vision ni audio).

## Casos de uso

- Asistente medico en dispositivo movil: el modelo puede ejecutarse en un iPhone con 12 GB de RAM a 32,3 tok/s de generacion y 745 tok/s de procesamiento de prompt (prompt de 2.706 tokens), lo que permite consultas medicas generales sin conexion y sin enviar datos a la nube.
- Aplicaciones de triaje informativo en entornos con conectividad limitada: al caber en un portatil M1 Pro con 16 GB (33 tok/s con streaming y cache de 4 GiB), es adecuado para zonas rurales o entornos clinicos con red restringida, siempre como informacion general.
- Formacion y simulacion para profesionales sanitarios: el modelo genera explicaciones y resumenes de conceptos medicos en conversaciones multi-turno, integrable en herramientas de estudio.
- Investigacion en inferencia MoE en movil: los predictores de expertos y el layout reordenado sirven como banco de pruebas para estudiar tecnicas de streaming de expertos y precarga en dispositivos con memoria limitada.
- Prototipado de chatbots medicos internos: con llama.cpp fork Vortiax Flow, el equipo puede validar flujos conversacionales antes de pasar a un despliegue en servidor con el modelo completo.
- Evaluacion de cuantizacion agresiva: al mantener los valores de Unsloth UD-IQ2_XXS, permite medir el impacto de la cuantizacion de 2 bits en tareas medicas frente al modelo en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Rendimiento de inferencia reportado por el autor (decodificacion voraz, mismas salidas que Gemma 4 26B-A4B en el mismo dispositivo y motor):

| Dispositivo | Metrica | Valor |
|---|---|---|
| iPhone 18 Pro Max (12 GB) | Procesamiento de prompt (2.706 tokens) | hasta 745 tok/s |
| iPhone 18 Pro Max (12 GB) | Generacion | hasta 32,3 tok/s |
| MacBook Pro M1 Pro (16 GB), streaming con cache de 4 GiB | Generacion | 33 tok/s |
| MacBook Pro M1 Pro (16 GB), modelo completo en memoria | Generacion | 39,5 tok/s |
| MacBook Pro M1 Pro (16 GB) | Prefill por capas completas (3.897 tokens) | 345 tok/s (274 sin prefill por capas) |

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF ocupa 10,22 GB; en iPhone 18 Pro Max con 12 GB funciona con streaming de expertos desde SSD. En MacBook Pro M1 Pro con 16 GB se recomienda streaming con cache de 4 GiB (33 tok/s) o cargar el modelo completo (39,5 tok/s).
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo reporta iPhone 18 Pro Max y MacBook Pro M1 Pro.
- Cabe en GPU de consumo: no disponible; no se han reportado pruebas en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Vortiax Flow v0.3 o superior (obligatorio). llama.cpp estandar no esta soportado; para ese caso debe usarse el GGUF original de Unsloth. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 32,3 tok/s de generacion y 745 tok/s de prompt en iPhone 18 Pro Max; 33-39,5 tok/s de generacion en M1 Pro de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it-VortiaxFlow-GGUF (este) | ~26B totales / ~4B activos | no disponible | UD-IQ2_XXS, GGUF con layout Vortiax Flow y predictores | HAI-DEF Terms of Use | Hugging Face, requiere Vortiax Flow |
| google/medgemma-2-26B-A4B-it | ~26B totales / ~4B activos | no disponible | pesos completos (formato no disponible) | HAI-DEF Terms of Use | Hugging Face, modelo base |
| unsloth/medgemma-2-26B-A4B-it-GGUF | ~26B totales / ~4B activos | no disponible | UD-IQ2_XXS y otras cuantizaciones GGUF | HAI-DEF Terms of Use | Hugging Face, compatible con llama.cpp estandar |

## Limitaciones y advertencias

- No apto para diagnostico ni tratamiento: la salida es informacion medica general, no consejo medico, y no debe usarse para decisiones clinicas.
- La cuantizacion UD-IQ2_XXS es agresiva (2 bits): se espera perdida de calidad frente al modelo en precision completa.
- La cabeza de salida podada limita la generacion a escritura latina por defecto; para otros alfabetos hay que activar `LLAMA_VOCAB_FULL_HEAD=1`.
- Modelo solo de texto; no se mencionan capacidades de vision ni audio.
- Requiere Vortiax Flow v0.3 o superior; no funciona con llama.cpp estandar.
- Restricciones de licencia: HAI-DEF Terms of Use, incluida la Seccion 3.2 y la Prohibited Use Policy; no se permite ningun uso que pudiera llevar a una autoridad sanitaria a considerar a Google fabricante de un dispositivo medico.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente relevante en dominio medico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto e idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/medgemma-2-26B-A4B-it-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- Repositorio Gemma 4 Vortiax Flow (formatos VPR1/VPT1): https://huggingface.co/FJ-Martinez/gemma-4-26B-A4B-it-VortiaxFlow-GGUF
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Prohibited Use Policy: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- llama.cpp: https://github.com/ggml-org/llama.cpp
