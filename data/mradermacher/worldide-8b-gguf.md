# mradermacher/WorldIDE-8B-GGUF

## Resumen

WorldIDE-8B-GGUF es la version cuantizada en formato GGUF del modelo WorldIDE-8B, desarrollado por el usuario mis2 y cuantizado por mradermacher. Se trata de un modelo de 8.190.735.360 parametros orientado a razonamiento espacial (spatial-reasoning) y modelos del mundo (world-models), construido sobre la base de Qwen3-VL segun las etiquetas de la model card, e incluye supervision relacional (relational-supervision) como parte de su entrenamiento.

El modelo esta disenado para tareas que requieren comprender relaciones espaciales y estructuras de mundo, un nicho poco cubierto por los modelos generalistas. Al estar disponible en GGUF con multiples niveles de cuantizacion (desde Q2_K hasta f16), puede ejecutarse en hardware de consumo mediante llama.cpp y herramientas compatibles, lo que facilita su evaluacion y despliegue local.

La licencia Apache 2.0 y su compatibilidad con endpoints estandar lo hacen atractivo para integracion en pipelines de investigacion y produccion. El repositorio ocupa 75,3 GB en total debido a la inclusion de todas las variantes de cuantizacion y los archivos multimodales (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3-VL (segun tags de la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no proporciona detalles tecnicos sobre la arquitectura interna, el numero de tokens de entrenamiento ni el proceso de alineacion (RLHF/DPO). Las etiquetas indican que el modelo deriva de Qwen3-VL, lo que sugiere una arquitectura transformer multimodal con capacidad de vision, y que incorpora "relational-supervision" y tecnicas orientadas a "world-models" y "spatial-reasoning".

Los archivos mmproj (multi-modal supplement) presentes en el repositorio confirman que el modelo conserva capacidades multimodales heredadas de la base Qwen3-VL. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens procesados ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Razonamiento espacial (spatial-reasoning) como capacidad principal declarada en las etiquetas del modelo.
- Modelado del mundo (world-models) y comprension de relaciones entre entidades.
- Capacidades multimodales (vision) heredadas de la base Qwen3-VL, con archivos mmproj incluidos.
- Generacion de texto conversacional (tag "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de escenas visuales con relaciones espaciales: el modelo puede recibir imagenes (via mmproj) y responder sobre la disposicion relativa de objetos, util en robotica y vision por computador.
- Investigacion en modelos del mundo: sirve como base para experimentos academicos sobre representacion de entornos y relaciones entre entidades, gracias a su entrenamiento con relational-supervision.
- Evaluacion local de modelos multimodales: al estar en GGUF con cuantizaciones desde 3,4 GB (Q2_K), permite probar capacidades de razonamiento espacial en portatiles o estaciones de trabajo sin GPU dedicada.
- Prototipado de asistentes conversacionales en ingles: el tag "conversational" y la licencia Apache 2.0 permiten integrarlo en chatbots experimentales orientados a consultas sobre imagenes o descripciones espaciales.
- Generacion de descripciones estructuradas de imagenes: util para etiquetado automatico de datasets donde importan las relaciones posicionales entre objetos.
- Integracion en pipelines de investigacion con endpoints compatibles: el tag "endpoints_compatible" facilita su despliegue en infraestructuras que consumen APIs de inferencia estandar.
- Fine-tuning sobre tareas espaciales especificas: con 8B parametros y licencia permisiva, es viable ajustarlo con LoRA para dominios concretos (mapas, planos, entornos 3D).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,4 GB
  - Q4_K_M: ~5,1 GB (recomendado por el cuantizador)
  - Q8_0: ~8,8 GB
  - f16: ~16,5 GB
  - Anadir ~0,9-1,3 GB si se usa el proyector multimodal (mmproj).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de 8 GB o mas con cuantizaciones Q4 y en GPUs de 16 GB o mas con Q8_0.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_S/Q4_K_M en tarjetas de 6-8 GB (dejando margen para contexto) y con Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldIDE-8B-GGUF | 8,19B | no disponible | Razonamiento espacial / world models (base Qwen3-VL) | Apache 2.0 | GGUF en HF |
| Qwen3-VL (base) | no disponible | no disponible | Multimodal generalista | no disponible | HF |
| Otros modelos de razonamiento espacial 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a la relacion con su modelo base Qwen3-VL, del que hereda arquitectura y capacidades multimodales.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 8B sin benchmarks publicados, se recomienda validacion en tareas criticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL si se redistribuye.
- Caveat de cuantizacion: las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad por el cuantizador; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre longitud de contexto, tool calling ni modo de razonamiento, lo que limita la evaluacion para casos de uso avanzados.
- El repositorio incluye archivos multimodales (mmproj) que deben descargarse por separado para aprovechar las capacidades de vision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WorldIDE-8B-GGUF
- Modelo base: https://huggingface.co/mis2/WorldIDE-8B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#WorldIDE-8B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
