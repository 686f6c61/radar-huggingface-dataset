# mradermacher/Nejtron-25M-Base-GGUF

## Resumen

Nejtron-25M-Base-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-25M-Base, desarrollado originalmente por Jadro-ML y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de tipo base (no instruido) con 24.648.192 parametros (aproximadamente 25 millones), entrenado sobre el dataset TinyStories de Ronen Eldan. Su proposito es generar texto narrativo sencillo en ingles, orientado a investigacion sobre modelos de lenguaje de muy pequeno tamano y a experimentacion con tecnicas de entrenamiento en dominios restringidos.

El modelo es relevante en el contexto de la investigacion en modelos pequenos: TinyStories demostro que modelos con pocos millones de parametros pueden producir texto coherente y gramaticalmente correcto si se entrenan sobre un corpus sintetico de vocabulario limitado. Esta version GGUF facilita su despliegue en entornos con recursos minimos, incluidos dispositivos de bajas prestaciones, mediante llama.cpp y herramientas compatibles.

La ficha se centra en la version cuantizada publicada por mradermacher, que ofrece 12 variantes de cuantizacion estatica (desde Q2_K hasta f16) con tamanos de aproximadamente 0,1 GB cada una. No se dispone de informacion publica sobre la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tags del repositorio) |
| Parametros totales | 24.648.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

Segun las etiquetas del repositorio, el modelo sigue una arquitectura transformer de tipo Llama, con 24,6 millones de parametros totales. El modelo base fue entrenado por Jadro-ML sobre el dataset roneneldan/TinyStories, un corpus sintetico de cuentos infantiles generado con GPT-3.5 y GPT-4, disenado especificamente para estudiar el aprendizaje de lenguaje en regimenes de bajos parametros. No se dispone de informacion publica sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Al tratarse de un modelo base, no incorpora alineamiento conversacional.

La version aqui descrita es una cuantizacion estatica generada por mradermacher mediante herramientas de conversion a GGUF desde el checkpoint original en formato Hugging Face. No se han publicado cuantizaciones ponderadas ni con imatrix para este modelo. Las innovaciones tecnicas destacables se limitan al propio enfoque TinyStories (curriculum implicito por vocabulario restringido) y a la disponibilidad de multiples niveles de cuantizacion que permiten ajustar el equilibrio entre calidad y tamano.

## Capacidades

- Generacion de texto narrativo sencillo en ingles, orientado a cuentos infantiles y frases cortas.
- Continuacion de texto a partir de un prompt (modelo base, sin formato de instrucciones).
- Capacidad limitada de razonamiento y coherencia mas alla de unas pocas frases, dada su escala.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues practicamente nulas: entrenado solo en ingles.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Compatible con endpoints y con el ecosistema llama.cpp/GGUF.

## Casos de uso

- Investigacion sobre modelos de lenguaje de muy bajo parametraje: permite reproducir experimentos de scaling laws y de calidad de generacion en entornos con recursos minimos, usando las cuantizaciones Q4_K_M o Q5_K_M.
- Educacion y docencia: sirve como ejemplo didactico de un transformer completo y desplegable en un portatil para explicar tokenizacion, atencion y generacion autoregresiva.
- Pruebas de infraestructura GGUF: util para validar pipelines de conversion, carga y benchmark de llama.cpp, Ollama o servidores compatibles con GGUF en hardware modesto.
- Generacion de cuentos sinteticos para data augmentation: puede producir narrativas cortas en ingles que sirvan como semilla o material de prueba en pipelines de datos.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo diminuto, permite comparar rapidamente la degradacion de calidad entre Q2_K, Q4_K_M y Q8_0 con coste computacional despreciable.
- Despliegue en dispositivos embebidos o Raspberry Pi: el tamano de 0,1 GB por cuantizacion permite ejecutarlo en CPU sin GPU, util para demos offline de generacion de texto.
- Prototipado de interfaces de generacion de texto: sirve como backend de pruebas en aplicaciones que luego migraran a modelos mayores, sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; las variantes Q4_K_M y Q5_K_M ocupan aproximadamente 0,1 GB en disco y una cantidad similar en memoria al cargar.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1050, RTX 3050, RTX 4090) es sobredimensionada; el modelo funciona igualmente en CPU.
- Cabe en cualquier GPU consumer e incluso en iGPU y en dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF, y transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles de forma publicada; por el tamano, se espera generacion en tiempo real incluso en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nejtron-25M-Base-GGUF | 24,6 M | no disponible | Apache 2.0 | GGUF | Base, TinyStories, solo ingles |
| Modelos TinyStories de referencia (p. ej. variantes de 1M-33M) | 1-33 M | no disponible | variable | safetensors/GGUF | Familia de investigacion original de Eldan et al. |
| Modelos Llama de menor tamano (p. ej. Llama 3.2 1B) | ~1.000 M | 128K (segun version) | Llama license | safetensors/GGUF | Mucho mayor capacidad, requiere mas recursos |

La comparacion directa con modelos de mayor tamano no es significativa en calidad; la alternativa natural son otras variantes de la familia TinyStories o modelos de menos de 50 M de parametros. No se dispone de datos de rendimiento comparativo publicados para este modelo concreto.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones ni mantiene conversaciones; requiere prompting de continuacion.
- Entrenado exclusivamente en ingles y sobre un corpus sintetico de vocabulario restringido; el vocabulario y los temas estan acotados a cuentos infantiles.
- Alta probabilidad de incoherencia y alucinacion fuera del dominio de TinyStories; no es fiable para tareas factuales.
- Longitud de contexto no documentada; se desconoce el maximo soportado.
- No apto para produccion en tareas de codigo, matematicas, razonamiento o atencion al cliente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo carece de garantias de calidad para tales fines.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar aun mas la coherencia; se recomienda Q4_K_M o superior para cualquier evaluacion seria.
- No hay cuantizaciones ponderadas ni imatrix publicadas por el autor de la conversion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nejtron-25M-Base-GGUF
- Modelo base original: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Nejtron-25M-Base-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
