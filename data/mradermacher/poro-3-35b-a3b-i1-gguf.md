# mradermacher/Poro-3-35B-A3B-i1-GGUF

## Resumen

Poro-3-35B-A3B-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas con tecnicas de imatrix (tipo i1), del modelo Poro-3-35B-A3B de LumiOpen. El modelo original es un transformer de mezcla de expertos (MoE) con 34.660.610.688 parametros totales y aproximadamente 3B parametros activos por token, segun indica la nomenclatura A3B del identificador. Está orientado a razonamiento y conversacion, con entrenamiento que incluye refuerzo (reinforcement learning), segun los metadatos del repositorio.

La relevancia practica de este repositorio es que permite ejecutar un MoE de ~35B en hardware modesto: las cuantizaciones van desde 7,7 GB (i1-IQ1_S) hasta 28,6 GB (i1-Q6_K), con las opciones recomendadas i1-Q4_K_M (21,3 GB) e i1-Q5_K_M (24,8 GB). Al activar solo una fraccion pequena de los parametros por token, el coste computacional por token es cercano al de un modelo de ~3B, lo que reduce la latencia frente a un denso de 35B.

Los idiomas declarados en la model card del modelo base son ingles (en) y fines (fi), y la licencia es Apache 2.0, lo que facilita su uso comercial. El autor de la cuantizacion es mradermacher, que publica tanto quants dinamicos (este repositorio) como estaticos en un repositorio paralelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el identificador y las etiquetas del modelo |
| Parametros totales | 34.660.610.688 |
| Parametros activos | aproximadamente 3B (derivado del sufijo A3B del nombre; dato no detallado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (tambien se incluye el fichero imatrix) |
| Idiomas soportados | ingles (en) y fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde Hugging Face; el repositorio admite transformers y llama.cpp-compatible) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 34,66 mil millones de parametros totales y una activacion aproximada de 3 mil millones por token, lo que lo clasifica como un MoE disperso de tipo 35B-A3B. La model card no detalla el numero de capas, cabezas de atencion, dimension del estado oculto ni el numero de expertos por capa, por lo que esos datos figuran como no disponibles. El entrenamiento incluye fases de reinforcement learning orientadas a razonamiento, segun las etiquetas del repositorio, aunque no se especifica el algoritmo (PPO, DPO, GRPO u otro) ni el numero de tokens de preentrenamiento.

Las cuantizaciones de este repositorio se han generado con el metodo imatrix (importancia ponderada por activaciones) y llevan el prefijo i1, lo que implica que los tensores se cuantizan de forma no uniforme para preservar mejor los pesos con mayor impacto. El autor indica que los quants IQ suelen ser preferibles a los no-IQ de tamano similar; como referencia, el fichero i1-Q6_K queda practicamente a nivel del Q6_K estatico. Los quants estaticos y, si existieran, los ficheros mmproj para vision estan en el repositorio paralelo mradermacher/Poro-3-35B-A3B-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles y fines (etiquetas conversational y language).
- Razonamiento de multiples pasos, reforzado mediante entrenamiento con reinforcement learning (etiqueta reasoning).
- Ejecucion como modelo MoE eficiente: solo se activa una fraccion de los parametros por token, lo que reduce el coste frente a modelos densos de igual tamano.
- Compatibilidad con el ecosistema GGUF (llama.cpp y derivados como Ollama o LM Studio) y con la infraestructura `endpoints_compatible` declarada en los metadatos.
- El modelo original es de vision segun la model card (menciona que es un "vision model" y remite los ficheros mmproj al repositorio estatico); la disponibilidad concreta de vision en las cuantizaciones de este repo requiere los ficheros mmproj del repo estatico.
- Soporte de cuantizacion personalizada a partir del fichero imatrix (0,5 GB) para quien quiera ajustar calidad y tamano.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni capacidades de audio.

## Casos de uso

- Asistencia conversacional en fines e ingles en servidores propios: el MoE activa ~3B parametros por token, por lo que las cuantizaciones i1-Q4_K_M o i1-Q5_K_M se pueden servir en una sola GPU de 24 GB y atender varias conversaciones con coste de computo reducido.
- Prototipado de agentes de razonamiento de varios pasos en entornos de desarrollo local: con la cuantizacion i1-IQ4_XS (18,9 GB) se puede desplegar en una RTX 4090 o A10 para pruebas de cadenas de razonamiento, dado que el entrenamiento declara reinforcement learning para razonamiento.
- Investigacion sobre dinamica de expertos en MoE: el fichero imatrix y los distintos niveles de cuantizacion (de IQ1 a Q6) permiten estudiar el efecto de la cuantizacion en un MoE de 35B activando solo ~3B por token, un caso de estudio interesante para la literatura de cuantizacion de MoE.
- Despliegues en hardware sin GPU o con deteccion parcial: las variantes i1-Q2_K, i1-IQ3_XXS o i1-Q3_K_S (entre 12,3 y 15,3 GB) permiten ejecutar el modelo en placas con VRAM reducida o mediante llama.cpp en CPU, a cambio de mayor degradacion.
- Inferencia privada: al ser pesos Apache 2.0 y ejecutarse localmente con llama.cpp, es adecuado para entornos que no pueden enviar texto a servicios en la nube, con los quants que caben en la GPU disponible.
- Analisis de rendimiento y comparativas de cuantizacion en evaluaciones: se pueden cargar distintos quants del mismo modelo para medir perplejidad y calidad de salida, usando el fichero imatrix del repositorio y la grafica de comparacion enlazada.
- Servicio multiusuario con `endpoints_compatible`: el modelo puede exponerse tras una capa compatible con la API de OpenAI (según el tag) para integrarlo en aplicaciones existentes sin reescribir clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K ni de otros conjuntos para el modelo base ni para las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,7 GB y 8,4 GB con i1-IQ1_S/IQ1_M; entre 9,7 y 11,8 GB con i1-IQ2_*; entre 12,3 y 18,3 GB con Q2/Q3; entre 18,9 y 21,3 GB con i1-IQ4_XS/i1-Q4_K_M; entre 24,1 y 28,6 GB con Q5/Q6. Anadir margen de 2 a 4 GB para KV cache y buffer.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para las cuantizaciones Q5/Q6; A100 40 GB, L40S, RTX 6000 Ada (48 GB) o RTX 5090 para Q4_K_M; una sola GPU de 24 GB (RTX 4090, A10G, RTX 3090 Ti) para i1-Q4_K_M o Q5_K_S ajustando la ventana de contexto.
- Consumer GPU: si cabe, en GPUs de 24 GB con i1-Q4_K_M o i1-IQ4_XS; en GPUs de 16 GB con i1-Q3_K_M (16,9 GB, ligeramente por encima, por lo que requiere offload）； en GPUs de 12 GB no cabe ningun quant fiable (el minimo de ~7,7 GB cabe en 12 GB solo en IQ1, con calidad muy degradada).
- Opciones de despliegue: llama.cpp (binario principal), Ollama, LM Studio, KoboldCpp; `endpoints_compatible` sugiere compatibilidad con servidores tipo API compatible OpenAI; el repo de cuantizacion no incluye pesos safetensors originales, que estan en LumiOpen/Poro-3-35B-A3B.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, la activacion de ~3B parametros por token sitúa la velocidad en el rango de un modelo denso de ~3B mas el coste de enrutar los expertos.
- Para vision, si se requiere: descargar los ficheros mmproj del repositorio estatico mradermacher/Poro-3-35B-A3B-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Poro-3-35B-A3B (este repo, cuantizados GGUF) | 34,66B / ~3B (MoE) | no disponible | Apache 2.0 | GGUF en Hugging Face | Ingles y fines; imatrix quants de 7,7 a 28,6 GB |
| LumiOpen/Poro-3-35B-A3B (original) | 34,66B / ~3B | no disponible | Apache 2.0 | Pesos completos en HF | Mismo modelo sin cuantizar; es el base_model |
| mradermacher/Poro-3-35B-A3B-GGUF (estaticos) | 34,66B / ~3B | no disponible | Apache 2.0 | GGUF sin imatrix | Incluye ficheros mmproj para vision |
| Modelos MoE de tamano similar (p. ej. Qwen3-30B-A3B, Mixtral 8x7B) | datos no disponibles en la fuente | no disponible | distintos | HF | No se dispone de comparativa oficial en la informacion |

No se han encontrado en la informacion proporcionada resultados de benchmarks que permitan comparar Poro-3-35B-A3B con otras alternativas; la comparativa se limita a datos estructurales.

## Limitaciones y advertencias

- Cobertura linguistica limitada: el modelo declara ingles y fines; el rendimiento en castellano no esta documentado y previsiblemente sera inferior al de modelos entrenados en espanol.
- Riesgo de alucinacion: como cualquier modelo generativo de ~35B, puede producir contenido factualmente incorrecto; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Cuantizaciones muy agresivas: i1-IQ1_S, i1-IQ1_M e i1-IQ2_XXS degradan la calidad de forma notable; el propio autor las describe como "for the desperate" o "mostly desperate". No se recomiendan para produccion.
- La model card no documenta la longitud de contexto, lo que dificulta planificar aplicaciones que dependan de ventanas largas; se debe verificar en la documentacion del modelo base LumiOpen/Poro-3-35B-A3B.
- El repositorio esta marcado como `endpoints_compatible` pero no se documenta una API concreta ni su version; la integracion en produccion requiere validacion.
- El tag de vision proviene del modelo base y del repo estatico: para usar imagen es necesario descargar los ficheros mmproj del repositorio estatico, no de este.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base por si impusiera condiciones adicionales (en la informacion disponible figura la misma licencia).
- El autor es un cuantizador comunitario (mradermacher): la reproducibilidad bit a bit frente a los pesos originales no esta garantizada por el mantenedor del modelo base.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; para usos sensibles se recomienda realizar pruebas propias.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Poro-3-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/LumiOpen/Poro-3-35B-A3B
- Quants estaticos y ficheros mmproj: https://huggingface.co/mradermacher/Poro-3-35B-A3B-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Poro-3-35B-A3B-i1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Poro-3-35B-A3B-i1-GGUF/resolve/main/Poro-3-35B-A3B.imatrix.gguf
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
