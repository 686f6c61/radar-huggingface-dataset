# mradermacher/CTRL-15B-A2.5B-i1-GGUF

## Resumen

CTRL-15B-A2.5B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base expedient-ai/CTRL-15B-A2.5B. Se trata de un modelo conversacional de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parametros totales y, segun el nombre del modelo, 2.500 millones de parametros activos por token. El repositorio pesa 56,8 GB e incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S hasta Q6_K, lo que permite desplegarlo en hardware muy diverso.

La relevancia de esta ficha radica en que el autor original no publica informacion detallada en la model card del repositorio de cuantizaciones: no hay licencia declarada, no se especifican idiomas ni pipeline, y las descargas y likes son cero en el momento de la consulta. Todo lo que se puede afirmar con certeza procede de los metadatos del repositorio y de los comentarios incrustados en el README, que indican cuantizaciones ponderadas con imatrix.

Por tanto, esta ficha documenta lo que se sabe del artefacto GGUF (tamanos, niveles de cuantizacion, origen) y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado. No se debe asumir ningun dato de rendimiento, licencia o capacidades que no aparezca en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500 millones (segun el nombre del modelo, A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1, ponderadas con imatrix) |

## Arquitectura y entrenamiento

El modelo base es expedient-ai/CTRL-15B-A2.5B, del que no se dispone de model card en la informacion proporcionada. El nombre sugiere una arquitectura MoE con 15.000 millones de parametros totales y 2.500 millones activos por token, pero no se detalla el numero de expertos, el mecanismo de enrutamiento ni la composicion del dataset de entrenamiento.

Las cuantizaciones de este repositorio son de tipo "i1", es decir, generadas con un dataset de calibracion ponderado (imatrix) para mejorar la calidad de los niveles de baja precision. Los comentarios del README confirman `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que la conversion se hizo desde pesos en formato Hugging Face. No se dispone de informacion sobre RLHF, DPO ni innovaciones de atencion.

## Capacidades

- Generacion de texto conversacional: la unica etiqueta funcional declarada es "conversational".
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el artefacto puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Razonamiento, codigo, matematicas, vision, audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue conversacional en local: al ser un GGUF con niveles desde IQ1_S hasta Q6_K, se puede ejecutar con llama.cpp u Ollama en estaciones de trabajo sin GPU dedicada, eligiendo el nivel de cuantizacion segun la memoria disponible.
- Prototipado rapido de chatbots: la etiqueta "conversational" y la compatibilidad con endpoints permiten montar un servicio de chat de prueba sin entrenamiento adicional.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K sobre el mismo modelo base.
- Inferencia en CPU: los niveles IQ2/IQ3 y Q4_0 reducen el peso del modelo lo suficiente para ejecutarlo en CPU con llama.cpp, util para entornos sin acelerador.
- Servicio en GPU de gama media: con Q4_K_M o Q5_K_M se puede servir el modelo en una GPU consumer con suficiente VRAM, aunque el dato exacto de VRAM no esta publicado.
- Integracion en pipelines de Hugging Face: el tag `endpoints_compatible` facilita desplegarlo como endpoint gestionado para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 15.000 millones de parametros totales requiere cargar todos los pesos en memoria; el nivel Q4_K_M de un modelo de este tamano suele rondar los 9-10 GB, y Q6_K cerca de 12-13 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, una RTX 4090 (24 GB) o una A100 (40/80 GB) podrian alojar los niveles altos; las GPU de 8-12 GB solo admitirian los niveles IQ1/IQ2/IQ3.
- Cabe en GPU consumer: probablemente si en RTX 3090/4090 con cuantizaciones Q4 o inferiores, segun el calculo orientativo anterior; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` apunta tambien a los endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de especificaciones completas del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor del modelo base antes de usarlo en produccion.
- Idiomas no declarados: no se puede garantizar soporte multilingue.
- Sin benchmarks publicados: no hay evidencia de calidad frente a alternativas.
- Sin model card del modelo base en la informacion disponible: se desconoce el dataset de entrenamiento, los sesgos y las limitaciones conocidas.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos especificos del autor.
- Cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS): pueden degradar notablemente la calidad; se recomienda validar antes de usar en produccion.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- El tag `nicoboss` en los comentarios del README no aporta informacion tecnica verificable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CTRL-15B-A2.5B-i1-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
