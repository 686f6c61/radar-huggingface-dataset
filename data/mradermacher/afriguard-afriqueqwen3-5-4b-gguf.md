# mradermacher/afriguard-afriqueqwen3.5-4b-GGUF

## Resumen

`afriguard-afriqueqwen3.5-4b-GGUF` es la version cuantizada en formato GGUF del modelo `zaher-m/afriguard-afriqueqwen3.5-4b`, un clasificador de texto orientado a seguridad (safety) y especializado en lenguas africanas. La cuantizacion la produce mradermacher, un autor habitual en el ecosistema de conversiones GGUF para llama.cpp, y se publica bajo licencia CC-BY-4.0.

El modelo base deriva de la familia Qwen3.5 en su variante de 4B, segun indica el nombre, y esta afinado para tareas de clasificacion de texto relacionadas con seguridad en diez idiomas africanos: amharico (am), hausa (ha), igbo (ig), oromo (om), shona (sn), suajili (sw), twi (tw), wolof (wo), yoruba (yo) y zulu (zu). Con 4.205.751.296 parametros, es un modelo compacto pensado para despliegue en entornos con recursos limitados.

Su relevancia radica en cubrir un nicho poco atendido: la moderacion y clasificacion de contenido en lenguas africanas de bajos recursos, donde la mayoria de los modelos de seguridad disponibles estan entrenados casi exclusivamente en ingles y otras lenguas mayoritarias. El repositorio GGUF incluye ademas ficheros mmproj, lo que sugiere soporte multimodal en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5, segun el nombre del modelo) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El nombre `afriqueqwen3.5-4b` indica que se trata de un fine-tuning de un modelo de la familia Qwen3.5 de aproximadamente 4B de parametros, aunque no se especifica si emplea atencion estandar, atencion lineal u otra variante. Los metadatos del Hub confirman 4.205.751.296 parametros totales y no indican que sea un modelo MoE.

Tampoco se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio GGUF es exclusivamente una ficha de cuantizacion generada por mradermacher: describe los ficheros disponibles, los tipos de cuantizacion y enlaces a guias de uso, pero no incluye informacion sobre el proceso de entrenamiento del modelo original. La presencia de ficheros `mmproj` (multi-modal projection) indica que el modelo base tiene capacidad multimodal, probablemente vision, aunque no se detalla.

## Capacidades

- Clasificacion de texto orientada a seguridad (pipeline `text-classification`), segun los metadatos del repositorio.
- Cobertura multilingue en diez lenguas africanas: amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu.
- Capacidad multimodal inferida por la presencia de ficheros mmproj (proyeccion multimodal), aunque no se especifica que modalidades cubre.
- Soporte de conversacion (tag `conversational` en los metadatos del Hub).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Moderacion de contenido en plataformas africanas: el modelo puede clasificar publicaciones, comentarios o mensajes en suajili, hausa, yoruba y otras lenguas del conjunto para detectar contenido inseguro, gracias a su entrenamiento especifico en estas lenguas y su tamano compacto.
- Filtrado de comentarios en redes sociales regionales: integrado como clasificador previo a la publicacion, permite marcar automaticamente mensajes potencialmente daninos en lenguas donde los moderadores humanos escasean.
- Deteccion de discurso de odio en foros comunitarios: con 4B de parametros y cuantizacion Q4_K_M (2,8 GB), puede desplegarse en servidores modestos para analizar en tiempo real el contenido generado por usuarios en lenguas africanas.
- Clasificacion de tickets de soporte: el modelo puede etiquetar consultas entrantes por categoria de riesgo o tematica en lenguas como el suajili o el zulu, facilitando el enrutamiento en centros de atencion regionales.
- Investigacion en NLP de bajos recursos: sirve como punto de partida para estudios sobre seguridad y moderacion en lenguas africanas, o como base para fine-tuning adicional en tareas especificas.
- Despliegue en entornos con hardware limitado: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en equipos con poca memoria, util en contextos donde no hay acceso a GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 8,5 GB (f16) segun la cuantizacion elegida; las opciones recomendadas Q4_K_S y Q4_K_M ocupan 2,7 GB y 2,8 GB respectivamente.
- GPU recomendadas: no se especifican; por tamano, el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con cualquier cuantizacion, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, kobold.cpp); los ficheros mmproj permiten el uso multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el modelo base pertenece a la familia Qwen3.5 de ~4B de parametros, pero no se aportan datos de rendimiento ni de otros clasificadores de seguridad multilingues para establecer una comparacion fundamentada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al estar entrenado especificamente en lenguas africanas, su comportamiento fuera de ese conjunto linguistico es incierto.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un clasificador, el riesgo se manifiesta mas en falsos positivos o negativos que en generacion libre.
- La cobertura linguistica se limita a las diez lenguas listadas; no hay garantia de rendimiento en otras lenguas africanas ni en ingles u otras lenguas mayoritarias.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar los terminos del modelo base original (`zaher-m/afriguard-afriqueqwen3.5-4b`) por si imponen condiciones adicionales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de clasificacion; se recomienda Q4_K_M o superior para produccion.
- No hay datos publicados de evaluacion, por lo que no es posible validar su fiabilidad en produccion sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/afriguard-afriqueqwen3.5-4b-GGUF
- Modelo base: https://huggingface.co/zaher-m/afriguard-afriqueqwen3.5-4b
- Pagina de descargas del autor: https://hf.tst.eu/model#afriguard-afriqueqwen3.5-4b-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de la cuantizacion: https://www.nethype.de/
