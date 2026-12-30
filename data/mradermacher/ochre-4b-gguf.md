# mradermacher/OCHRE-4B-GGUF

## Resumen

OCHRE-4B-GGUF es la version cuantizada en formato GGUF del modelo OCHRE-4B, publicado por el usuario mradermacher a partir del repositorio original lbuess/OCHRE-4B. El modelo tiene aproximadamente 4.000 millones de parametros y se distribuye en un unico repositorio con 12 cuantizaciones distintas, lo que permite ejecutarlo en hardware muy variado, desde CPU con llama.cpp hasta GPUs de consumo.

La ficha disponible no incluye licencia, idiomas soportados, pipeline ni model card tecnica del autor original. Esto limita la evaluacion a los metadatos de cuantizacion: no se especifican arquitectura, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. Se recomienda tratar esta ficha como referencia de disponibilidad y formato, y consultar el repositorio original lbuess/OCHRE-4B para los datos tecnicos.

Esta version es relevante para desarrolladores que ya usan OCHRE-4B y necesitan ejecutarlo en entornos con VRAM limitada o sin GPU dedicada. Las cuantizaciones disponibles cubren desde 2 bits hasta 16 bits en coma flotante, lo que permite ajustar el equilibrio entre fidelidad y uso de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | ~4.000 millones (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura ni de entrenamiento en la informacion disponible. La model card solo indica que se trata de cuantizaciones estaticas del modelo original lbuess/OCHRE-4B, generadas con quantize_version 2 y convert_type hf. Los metadatos no especifican si la arquitectura es transformer densa, MoE, SSM o hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas como RLHF o DPO.

Tampoco se documentan innovaciones tecnicas asociadas al modelo, como decodificacion especulativa o atencion lineal. Cualquier evaluacion arquitectonica deberia remitirse al repositorio original.

## Capacidades

- Generacion de texto: no confirmado por la model card, aunque es la funcion esperada en un modelo de lenguaje cuantizado en GGUF.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo think, vision, audio): no disponible.

## Casos de uso

- Ejecucion local en CPU: las cuantizaciones Q3_K_S y Q2_K permiten ejecutar el modelo con llama.cpp en equipos sin GPU, util para prototipos y pruebas aisladas.
- Despliegue en GPUs de consumo: las variantes Q4_K_M y Q5_K_M caben en tarjetas con 6-8 GB de VRAM, adecuadas para aplicaciones de escritorio.
- Servidores con Ollama o llama.cpp server: el formato GGUF se integra directamente en estas herramientas para ofrecer una API local de generacion de texto.
- Evaluacion comparativa de cuantizaciones: disponer de 12 variantes permite medir el impacto de cada nivel de cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Prototipado de aplicaciones de chat: un modelo de ~4B cuantizado a Q4_K_M se puede usar para probar interfaces conversacionales sin invertir en infraestructura.
- Investigacion sobre degradacion por cuantizacion: el repositorio resulta util para estudiar como afecta IQ4_XS, Q3_K o Q2_K frente a la version f16 en tareas concretas.
- Inferencia en edge o dispositivos sin acelerador: la combinacion de bajo tamano y formato GGUF facilita ejecutarlo en portatiles y equipos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Q2_K ronda los 2 GB, Q4_K_M alrededor de 2,5-3 GB, Q8_0 cerca de 4-5 GB y x-f16 aproximadamente 8 GB para pesos.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070 o superiores para versiones Q4_K_M y Q5_K_M; A100 o H100 no son necesarias por tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para cuantizaciones Q4_K_M y superiores; Q2_K y Q3_K_S pueden caber en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y servidores compatibles con GGUF. vLLM y TGI no son el formato recomendado para GGUF, aunque algunas versiones permiten carga experimental.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OCHRE-4B-GGUF (este) | ~4B | no disponible | no disponible | GGUF | Hugging Face |
| OCHRE-4B original | ~4B | no disponible | no disponible | no disponible | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks no se puede caracterizar.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: la licencia no esta indicada, por lo que no se puede asumir uso comercial sin consultar el repositorio original.
- Caveat importante: al ser cuantizaciones de terceros (mradermacher), la fidelidad respecto al modelo original depende del nivel de cuantizacion; Q2_K y Q3_K pueden degradar la calidad de forma notable.
- No hay informacion sobre el pipeline, los idiomas o el modelo base mas alla del enlace a lbuess/OCHRE-4B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OCHRE-4B-GGUF
- Modelo original: https://huggingface.co/lbuess/OCHRE-4B
