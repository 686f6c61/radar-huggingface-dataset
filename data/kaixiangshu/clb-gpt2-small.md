# Kaixiangshu/clb-gpt2-small

## Resumen

Kaixiangshu/clb-gpt2-small no es un modelo generativo al uso, sino un artefacto de interpretabilidad mecanística construido sobre GPT-2 Small de OpenAI. El repositorio contiene tablas de direcciones léxicas indexadas por palabra y una "columna vertebral" lineal ajustada (linear backbone), empaquetadas bajo la librería `counterfactual-lexical-basis` (CLB). El objetivo es proporcionar bases contrafactuales por capa que permitan analizar cómo GPT-2 Small representa y transforma tokens léxicos a lo largo de sus 12 bloques transformer.

El autor, Kaixiang Shu, publica varios presets: `figure1` (24.576 ventanas, donantes 16/16) y `paper-8x` con referencia `adjacent` para las 12 capas (196.608 ventanas, donantes 16/1), además de un bundle `input` en la capa 11. Las mediciones se realizaron sobre GPT-2 Small, un transformer decoder de 124 millones de parámetros con contexto de 1.024 tokens y vocabulario BPE de 50.257 entradas.

Su relevancia es acotada pero específica: sirve a investigadores que reproducen experimentos de interpretabilidad sobre GPT-2 y necesitan las direcciones y el backbone ya ajustados, sin reentrenar. No está pensado para inferencia generativa, clasificación ni despliegue en producción; es material de análisis reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 Small (transformer decoder) como modelo base; el artefacto añade tablas de direcciones y backbone lineal |
| Parametros totales | No disponible para el artefacto CLB; el modelo base GPT-2 Small tiene 124 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el artefacto; GPT-2 Small usa 1.024 tokens |
| Tipos de cuantizacion | No disponible (tablas en FP32 y backbone en FP64 según model card) |
| Idiomas soportados | No disponible (las mediciones usan WikiText en inglés) |
| Licencia | Apache 2.0 (direcciones y backbone); GPT-2 subyacente bajo licencia OpenAI GPT-2 |
| Formato de pesos | safetensors; shards de reproducción adicionales |
| Libreria | counterfactual-lexical-basis |
| Tamano del repo | 1,9 GB |
| Dataset de medicion | Salesforce/wikitext (WikiText-2 y WikiText-103, raw-v1) |
| Capas cubiertas | 1 a 12 (numeracion uno-based, tras el bloque y antes de la normalizacion final) |
| Presets | figure1, paper-8x (adjacent en L1-L12, input en L11) |

## Arquitectura y entrenamiento

El artefacto se apoya en GPT-2 Small, un transformer decoder de 12 bloques con atención multi-cabeza, normalización previa y embeddings posicionales aprendidos. Sobre ese modelo, CLB ajusta un backbone lineal y construye tablas de direcciones por palabra para cada capa seleccionada. Las direcciones conservan los valores FP32 archivados y los parámetros del backbone los valores FP64, según indica la model card.

Las mediciones se realizaron sobre pasajes muestreados y tokenizados de WikiText-2 y WikiText-103 (raw-v1), con ventanas contrafactuales: 24.576 para `figure1` (donantes 16/16) y 196.608 para `paper-8x` con referencia `adjacent` (donantes 16/1). Los shards opcionales en `reproduction/` contienen las extracciones de entrenamiento congeladas para reconstruir los diccionarios. No se documentan fases de RLHF, DPO ni ajuste supervisado generativo; el proceso es de ajuste de direcciones y backbone, no de entrenamiento de un modelo de lenguaje.

La innovación técnica es el propio concepto de base léxica contrafactual: direcciones por palabra que permiten sustituir o contrastar representaciones en una capa concreta y medir el efecto en la salida. La carga es selectiva: al cargar una capa solo se descargan su catálogo, configuración, vocabulario y fichero de tensores.

## Capacidades

- No es un modelo generativo desplegable: no produce texto, código ni respuestas.
- Proporciona tablas de direcciones léxicas por palabra y capa para GPT-2 Small.
- Incluye un backbone lineal ajustado para transformar o proyectar representaciones.
- Permite análisis contrafactual por capa con presets `figure1` y `paper-8x`.
- Soporta selección de capa (1-12) y referencia (`input` o `adjacent`).
- Carga selectiva por capa para reducir descarga y memoria.
- Shards de reproducción para reconstruir diccionarios desde las extracciones congeladas.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; las mediciones usan corpus en inglés.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: cargar el preset `paper-8x` con referencia `adjacent` en una capa concreta y contrastar las direcciones con los resultados publicados, evitando reajustar el backbone.
- Análisis de representaciones léxicas en GPT-2 Small: inspeccionar cómo una palabra como `pine` se codifica en la capa 1 con el preset `figure1` (la model card cita `pine [self]` en +1,083) y comparar con otras capas.
- Auditoría de sesgos léxicos: usar las tablas por palabra para medir desplazamientos de representación entre contextos y cuantificar asimetrías en el vocabulario.
- Docencia en mecanística: emplear los bundles como material didáctico para explicar intervenciones contrafactuales en transformers pequeños sin entrenar desde cero.
- Validación de pipelines de interpretabilidad: integrar el backbone lineal en herramientas propias y comprobar que las proyecciones coinciden con las archivadas en FP64.
- Reconstrucción de diccionarios: usar los shards de `reproduction/` para regenerar las tablas y verificar la reproducibilidad de las extracciones de WikiText.
- Estudio de la estabilidad por capa: comparar los presets `adjacent` (16/1 donantes) frente a `input` (16/16) en la capa 11 para evaluar el efecto del tipo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo completo ocupa 1,9 GB en disco. La carga selectiva por capa reduce el consumo, pero no se documenta la VRAM por bundle.
- GPU recomendadas: no disponibles; al ser un artefacto de análisis sobre GPT-2 Small (124 M), cualquier GPU con suficiente memoria para el bundle seleccionado debería bastar.
- GPU de consumo: probablemente viable en RTX 3060/4060 o superiores para bundles individuales, aunque no hay cifras publicadas.
- Despliegue: no aplica vLLM, TGI ni llama.cpp; la carga se realiza con la librería `counterfactual-lexical-basis` mediante `CLB.from_pretrained`.
- Latencia y throughput: no disponibles; el uso es analítico, no de inferencia interactiva.
- Almacenamiento: 1,9 GB para el repo completo; conviene fijar `revision=` al citar resultados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaixiangshu/clb-gpt2-small | Artefacto de interpretabilidad sobre GPT-2 Small | No disponible (base 124 M) | No disponible (base 1.024) | Apache 2.0 | Hugging Face |
| openai-community/gpt2 | Modelo generativo base | 124 M | 1.024 | OpenAI GPT-2 | Hugging Face |
| Artefactos SAE sobre GPT-2 (p. ej. sparse autoencoders) | Interpretabilidad | Variable | No aplica | Variable | Variable |

No se dispone de comparativas cuantitativas publicadas entre este artefacto y alternativas de interpretabilidad en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal no tiene sentido.
- Las mediciones se limitan a GPT-2 Small y a WikiText en inglés; no hay evidencia de generalización a otros modelos o idiomas.
- La licencia Apache 2.0 cubre solo los derechos licenciables por el autor; el GPT-2 subyacente mantiene la licencia de OpenAI y los datos de WikiText tienen condiciones propias (CC BY-SA y GFDL según la model card).
- Riesgo de alucinación no aplica al artefacto, pero cualquier conclusión extraída de las direcciones debe validarse contra el modelo base.
- Los valores archivados (FP32 en tablas, FP64 en backbone) deben respetarse para reproducibilidad; redondear o recuantizar puede alterar los resultados.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria independiente.
- La numeración de capas es uno-based y se sitúa tras el bloque y antes de la normalización final; un error de indexación invalida las comparaciones.
- No se documentan sesgos del artefacto; los sesgos del GPT-2 subyacente pueden reflejarse en las direcciones léxicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaixiangshu/clb-gpt2-small
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Dataset WikiText (Salesforce): https://huggingface.co/datasets/Salesforce/wikitext/blob/b08601e04326c79dfdd32d625aee71d232d685c3/README.md
- Licencia Apache 2.0 del artefacto: https://huggingface.co/Kaixiangshu/clb-gpt2-small/blob/main/LICENSE
- Licencia OpenAI GPT-2: https://huggingface.co/Kaixiangshu/clb-gpt2-small/blob/main/LICENSES/OpenAI-GPT-2.txt
