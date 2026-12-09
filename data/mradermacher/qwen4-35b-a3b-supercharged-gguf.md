# mradermacher/Qwen4-35B-A3B-Supercharged-GGUF

## Resumen

Qwen4-35B-A3B-Supercharged-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF generadas por mradermacher a partir del modelo base Qwen4-35B-A3B-Supercharged, publicado por el usuario bsanch52. El modelo base se presenta como una variante de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), segun indica el sufijo "A3B" (aproximadamente 3.000 millones de parametros activos) y el total de 35.000 millones que figura en el nombre. El repositorio proporciona unicamente los pesos cuantizados para inferencia local, no el modelo original ni informacion sobre su entrenamiento.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye model card descriptiva, no declara licencia, no especifica idiomas y no aporta resultados de evaluacion. La unica informacion tecnica verificable es el conjunto de cuantizaciones disponibles (Q2_K a Q8_0, ademas de F16 e IQ4_XS) y el tamano del repositorio (36,7 GB). El dato de parametros totales reportado en safetensors asciende a 56.376.690.560, cifra que no coincide con los 35.000 millones sugeridos por el nombre, lo que apunta a una discrepancia que el usuario debe verificar antes de desplegar el modelo.

Se trata, por tanto, de un artefacto de cuantizacion orientado a pruebas de inferencia con llama.cpp y herramientas compatibles, no de un lanzamiento oficial documentado. Cualquier evaluacion de capacidades, calidad o idoneidad para produccion queda fuera del alcance de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun el sufijo A3B del nombre; no confirmado en la model card |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre indica 35B, discrepancia no resuelta |
| Parametros activos | aproximadamente 3B (inferido del sufijo A3B); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, quantize_version 2) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base mas alla de la inferencia que permite el nombre: un transformer con mezcla de expertos de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El repositorio es exclusivamente un conjunto de cuantizaciones estaticas generadas con un pipeline de conversion a GGUF (convert_type hf, quantize_version 2, output_tensor_quantised 1), por lo que no aporta detalles sobre datos de entrenamiento, numero de tokens, composicion del corpus ni procesos de alineacion como RLHF o DPO.

Tampoco se documenta ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, modos de razonamiento) ni se incluye el tokenizador o la configuracion del modelo original en la informacion proporcionada. El unico dato estructural verificable es la lista de cuantizaciones, que cubre desde 2 bits hasta 16 bits y permite ajustar el equilibrio entre calidad y memoria.

## Capacidades

- Generacion de texto conversacional: la unica etiqueta funcional declarada es "conversational".
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el formato GGUF puede servirse mediante endpoints compatibles con llama.cpp.
- Razonamiento, codigo, matematicas, vision, audio y tool calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declara ningun idioma.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: al estar en formato GGUF, el modelo puede cargarse con llama.cpp u Ollama para experimentar con generacion de texto en hardware de gama alta, ajustando la cuantizacion al presupuesto de memoria.
- Pruebas de integracion en pipelines de servidores compatibles: el tag endpoints_compatible permite desplegarlo detras de servicios que acepten GGUF, util para validar latencia y calidad antes de adoptar el modelo base.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes (de Q2_K a F16), lo que facilita medir la degradacion de calidad y el ahorro de memoria en cada nivel de compresion.
- Prototipado de asistentes conversacionales: dado el tag conversational, sirve para construir demos de chat multi-turno en local sin depender de APIs externas.
- Investigacion sobre modelos MoE: permite estudiar el comportamiento de un modelo con aproximadamente 3B de parametros activos en escenarios de recursos limitados, comparando el rendimiento frente a modelos densos de tamano similar.
- Despliegue en entornos con conectividad restringida: al ser pesos descargables y ejecutables sin conexion, encaja en laboratorios o instalaciones aisladas donde no se permite el acceso a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; a partir del tamano del repositorio (36,7 GB) y de los 56.376 millones de parametros reportados, la cuantizacion F16 requeriria del orden de 110 GB, Q8_0 alrededor de 60 GB, Q4_K_M en torno a 32-35 GB y Q2_K cerca de 18-20 GB. Son estimaciones a partir del tamano de pesos, no datos del autor.
- GPU recomendadas: no disponibles. Por volumen de pesos, las cuantizaciones altas exigen GPU de centro de datos (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; las cuantizaciones Q4 y Q2 podrian caber en una RTX 4090 de 24 GB solo en los niveles mas agresivos.
- Compatibilidad con GPU de consumo: posible en RTX 4090 (24 GB) unicamente con cuantizaciones Q2_K o IQ4_XS, con la consiguiente perdida de calidad; no cabe en GPU de 8-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints que acepten este formato. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged-GGUF (este) | 56,4B reportados; 35B en el nombre | aproximadamente 3B (inferido) | no disponible | no disponible | GGUF |
| Modelos MoE comparables de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas densas de ~30-35B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: el dato de safetensors (56,4B) no coincide con los 35B del nombre; conviene verificar la configuracion real antes de dimensionar el hardware.
- Ausencia de model card: no hay descripcion de arquitectura, entrenamiento, datos ni limitaciones, lo que impide evaluar sesgos y riesgos de alucinacion con fundamento.
- Licencia no declarada: no puede confirmarse el uso comercial; es imprescindible consultar la licencia del modelo base (bsanch52/Qwen4-35B-A3B-Supercharged) antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real y la calidad en castellano.
- Cuantizaciones agresivas: Q2_K e IQ4_XS degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior, con el coste de memoria asociado.
- Procedencia no oficial: el modelo base lo publica un usuario particular, no el equipo oficial de Qwen, por lo que no hay garantias de calidad ni de soporte.
- Sin benchmarks: no existen resultados publicados que permitan comparar su rendimiento con alternativas.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado en este caso por falta de evaluaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Supercharged-GGUF
- Modelo base: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged
