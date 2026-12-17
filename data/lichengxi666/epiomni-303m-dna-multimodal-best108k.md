# lichengxi666/EpiOmni-303M-DNA-Multimodal-best108k

## Resumen

EpiOmni-303M-DNA-Multimodal-best108k es un modelo de 303 millones de parametros publicado por el usuario lichengxi666 en Hugging Face, orientado a genomica y epigenomica. Segun las etiquetas del repositorio, el modelo trabaja con ADN, histonas, metilacion de ADN, regulacion cis y arquitectura 3D del genoma, lo que sugiere un modelo multimodal que integra distintas capas de informacion epigenetica sobre secuencia de ADN.

Se distribuye en formato safetensors con un tamano de repositorio de 3,6 GB y acceso restringido (gated), es decir, requiere aceptar condiciones en Hugging Face antes de la descarga. El nombre del checkpoint ("best108k") apunta a un punto de control seleccionado tras aproximadamente 108.000 pasos de entrenamiento, aunque este dato no esta confirmado en la informacion disponible.

El modelo resulta relevante para la investigacion en biologia computacional porque propone un enfoque unificado para tareas de regulacion genica que tradicionalmente se abordan con modelos separados por modalidad. No obstante, la informacion publica disponible es muy limitada: no consta model card con detalles de arquitectura, datos de entrenamiento ni resultados de evaluacion, y el repositorio presenta un numero muy bajo de descargas (4) y likes (0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de biologia; detalles no publicados) |
| Parametros totales | 303.340.446 (segun metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura en los metadatos disponibles. Las etiquetas indican que el modelo es multimodal y que cubre ADN, histonas, metilacion de ADN, regulacion cis y arquitectura 3D del genoma, lo que sugiere un codificador de secuencia combinado con cabezas o adaptadores para distintas modalidades epigeneticas. El sufijo "best108k" del nombre del checkpoint sugiere que se selecciono como mejor punto de control tras unas 108.000 iteraciones de entrenamiento, pero no hay confirmacion oficial de este dato.

Tampoco se dispone de informacion sobre el numero de tokens o pares base utilizados en el entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). Todos estos apartados deben considerarse "no disponibles" hasta que el autor publique una model card completa.

## Capacidades

- Procesamiento de secuencias de ADN y representaciones asociadas a genomica.
- Integracion de senales epigeneticas: histonas, metilacion de ADN y regulacion cis.
- Modelado de arquitectura 3D del genoma (segun etiquetas del repositorio).
- Capacidades multilingues limitadas a ingles y chino en los metadatos del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de vision, audio o generacion de texto general: no disponibles; el modelo esta orientado a biologia.

## Casos de uso

- Prediccion de elementos regulatorios: el modelo puede utilizarse para puntuar regiones genomicas candidatas a partir de la combinacion de secuencia de ADN y marcas epigeneticas, ayudando a priorizar enhancers y promotores en estudios de regulacion cis.
- Analisis de metilacion de ADN: integrando senales de metilacion, el modelo puede emplearse para clasificar regiones diferencialmente metiladas y relacionarlas con estados de cromatina, util en estudios de epigenetica del cancer.
- Modelado de conformacion 3D del genoma: dado que el repositorio etiqueta arquitectura 3D, el modelo puede apoyar la prediccion de contactos entre regiones genomicas y la identificacion de dominios topologicos asociados.
- Anotacion funcional de variantes: el modelo puede servir como componente de puntuacion en pipelines de interpretacion de variantes no codificantes, combinando contexto de secuencia y estado epigenetico.
- Investigacion de estados de cromatina: con senales de histonas, el modelo puede clasificar segmentos genomicos en estados de cromatina (promotor activo, enhancer, heterocromatina) para segmentacion automatizada de genomas.
- Exploracion en laboratorio seco: investigadores pueden cargar los pesos safetensors en PyTorch para hacer fine-tuning en tareas especificas de su organismo de interes, aprovechando el tamano moderado de 303M parametros para experimentacion rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos (303M x 4 bytes), mas memoria para activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB para pesos, mas activaciones; en la practica, entre 1 y 2 GB dependiendo de la longitud de secuencia.
- En cuantizacion de 8 bits: aproximadamente 0,3 GB para pesos; en 4 bits, aproximadamente 0,15 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente por capacidad de memoria; para entrenamiento o fine-tuning se recomienda A100 o H100 por throughput y memoria.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama media con 8 GB de VRAM.
- Opciones de despliegue: al ser un modelo de biologia en safetensors/PyTorch, el despliegue tipico es via scripts de PyTorch o Hugging Face Transformers si el autor publica configuracion; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EpiOmni-303M-DNA-Multimodal-best108k | 303M | no disponible | no disponible | Gated en Hugging Face |
| Nucleotide Transformer (InstaDeep) | 500M - 2,5B | hasta 12 kb (segun variante) | abierta (segun variante) | Publico en Hugging Face |
| DNABERT-2 | ~117M | hasta 10 kb aprox. | abierta | Publico en Hugging Face |
| HyenaDNA | 1M - 7M | hasta 1M tokens | abierta | Publico en Hugging Face |

La comparativa es aproximada: no se dispone de datos de rendimiento de EpiOmni-303M para contrastar con estos modelos. La principal diferencia de EpiOmni es su caracter multimodal (integracion de epigenomica y arquitectura 3D), frente a modelos como DNABERT-2 o Nucleotide Transformer, centrados en secuencia de ADN.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no haber model card, no se documentan sesgos en los datos de entrenamiento ni en la representacion de organismos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en la interpretacion de predicciones biologicas; sin evaluacion publicada, los resultados deben tratarse como experimentales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas declarados (en, zh) probablemente se refieren a metadatos o documentacion, no a la tarea biologica.
- Restricciones de licencia: la licencia no esta disponible; el acceso es restringido (gated), por lo que el uso comercial no puede asumirse sin consultar las condiciones del repositorio.
- Caveats para produccion: el modelo tiene 4 descargas y 0 likes, no presenta model card ni benchmarks, y no se especifica el pipeline; no es recomendable para produccion sin validacion propia y sin confirmar la licencia.
- El checkpoint "best108k" sugiere un punto de entrenamiento intermedio; no hay garantia de que sea el mejor modelo final del autor.

## Enlaces

- Hugging Face: https://huggingface.co/lichengxi666/EpiOmni-303M-DNA-Multimodal-best108k
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
