# mradermacher/Mida-LM-3B-Base-GGUF

## Resumen

Mida-LM-3B-Base-GGUF es la version cuantizada en formato GGUF del modelo base t4t455/Mida-LM-3B-Base, un modelo de lenguaje de 3.085.938.688 parametros (~3,09B) orientado a conversacion y personajes en ruso. La cuantizacion la realiza mradermacher, un publicador conocido de versiones GGUF de modelos open source, y esta pensada para ejecucion local con llama.cpp y derivados (Ollama, LM Studio, etc.).

El modelo base se entrena mediante SFT sobre el dataset t4t455/Mida-Personality-Dataset y emplea tecnicas de entrenamiento descentralizado (DiLoCo, segun las etiquetas de la model card). Su relevancia practica radica en que ofrece un modelo conversacional en ruso de tamano compacto (3B) que puede ejecutarse en hardware de consumo, con licencia Apache 2.0 y pesos disponibles en cuantizaciones desde Q2_K (1,4 GB) hasta f16 (6,3 GB).

La informacion publicada sobre arquitectura interna, longitud de contexto, datos de entrenamiento detallados y benchmarks es muy limitada; los apartados correspondientes indican "no disponible" cuando no hay datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de atencion, etc.) en la informacion proporcionada. Las etiquetas de la model card indican que el entrenamiento utiliza SFT (supervised fine-tuning) sobre el dataset t4t455/Mida-Personality-Dataset, y que se emplea DiLoCo (Distributed Low-Communication training) como metodo de entrenamiento descentralizado.

El modelo esta orientado a conversacion con personajes ("character") en ruso. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Esta version GGUF es una cuantizacion estatica del modelo base original; mradermacher indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicacion.

## Capacidades

- Generacion de texto en ruso, orientada a conversacion y roleplay con personajes.
- Fine-tuning supervisado (SFT) para comportamiento conversacional segun el dataset de personalidad.
- Etiquetas de la model card indican compatibilidad con endpoints (endpoints_compatible) y uso conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ruso segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Chatbot conversacional en ruso para atencion al cliente: el modelo puede gestionar dialogos multi-turno en ruso con un perfil de personalidad definido mediante SFT; su tamano de 3B permite desplegarlo en una sola GPU de consumo.
- Roleplay y personajes virtuales: el entrenamiento sobre Mida-Personality-Dataset y la etiqueta "character" lo hacen adecuado para aplicaciones de entretenimiento o simulacion de personajes en ruso.
- Prototipado local en estaciones de trabajo sin GPU dedicada: con cuantizaciones Q4_K_M (2,0 GB) o Q4_K_S (1,9 GB) puede ejecutarse en CPU con llama.cpp, lo que facilita pruebas rapidas de pipelines conversacionales.
- Educacion y practica de idiomas: como modelo solo en ruso, puede emplearse en tutoria conversacional o generacion de ejercicios en ese idioma, aunque sin garantias de precision factual.
- Generacion de texto creativo en ruso: cuentos, dialogos o guiones breves, aprovechando el ajuste conversacional del modelo.
- Investigacion sobre entrenamiento descentralizado (DiLoCo): el modelo sirve como caso de estudio reproducible de un modelo 3B entrenado con tecnicas descentralizadas y publicado con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,4 GB
  - Q4_K_M: ~2,0 GB
  - Q8_0: ~3,4 GB
  - f16: ~6,3 GB
- GPU recomendadas: no hay datos especificos del autor; por tamano, cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones Q4-Q8. Una RTX 3060/4060 (8-12 GB) o superior permite ejecutar Q8_0 con contexto amplio; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la model card referencia la guia de uso de GGUF de TheBloke.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mida-LM-3B-Base-GGUF | ~3,09B | No disponible | Ruso | Apache 2.0 | GGUF |
| Modelos comparables de 3B en ruso | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no se incluyen alternativas para no inventar datos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado sobre un dataset de personalidad concreto, puede reflejar sesgos de ese dataset.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; no hay evaluaciones publicadas de factualidad.
- Limitaciones de contexto o idioma: solo ruso segun los metadatos; la longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base t4t455/Mida-LM-3B-Base y del dataset de entrenamiento.
- Caveats para produccion: es un modelo base ajustado con SFT, no un modelo alineado con RLHF; no hay datos de seguridad, toxicidad ni evaluaciones de calidad. Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio publicador. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mida-LM-3B-Base-GGUF
- Modelo base: https://huggingface.co/t4t455/Mida-LM-3B-Base
- Dataset: https://huggingface.co/datasets/t4t455/Mida-Personality-Dataset
- Lista de descargas del publicador: https://hf.tst.eu/model#Mida-LM-3B-Base-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
