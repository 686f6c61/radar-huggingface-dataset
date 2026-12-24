# amkyawdev/amk-mft

## Resumen

AMK-MFT (AMK NanoBit Modular Fine-Tuning Engine) es un paquete de referencia en PyTorch publicado por el usuario `amkyawdev` el 21 de diciembre de 2026. No es un modelo de lenguaje aislado, sino un andamiaje modular que agrupa un cerebro de texto y razonamiento denominado NanoBit, un agente orquestado por MCP y CLI, interfaces de generacion y edicion de imagenes, vision por camara, seguimiento de objetos y movimiento, y sincronizacion remota entre dispositivos.

El propio autor lo describe como una release de referencia y andamiaje ("reference / scaffold"): no es la implementacion oficial de Microsoft BitNet, no incluye inferencia BitNet de produccion y no empaqueta modelos de difusion, detectores, modelos de pose ni un APK de Android. La arquitectura es CPU-first con soporte opcional de CUDA, y el entrenamiento se basa en LoRA hibrilo con seleccion de capas, modulos y tensores concretos, con checkpoint/resume, enrutado de datasets, puertas de evaluacion y exportacion de adaptadores.

Su relevancia es limitada pero identificable: sirve como plantilla reproducible para proyectos de ajuste fino modular con soporte de agente, vision y sincronizacion, y publica junto al modelo un dataset limpio en birmano (`amkyawdev/myanmar-llm-data-clean`). El repositorio ocupa 1,2 GB y la libreria declarada es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete PyTorch modular con cerebro NanoBit (referencia, no BitNet) y modulos especialistas independientes (imagegen, vision, tracking); la arquitectura interna del cerebro no se detalla en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona "NanoBit" y "bitnet-reference" como etiquetas, sin especificar esquemas de cuantizacion) |
| Idiomas soportados | Ingles (`en`) y birmano (`my`) |
| Licencia | No disponible en la ficha tecnica de Hugging Face; una insignia de la model card declara Apache-2.0 |
| Formato de pesos | No se especifica; el repositorio usa `safetensors` o `pytorch` segun la libreria declarada; tamano del repo 1,2 GB |

## Arquitectura y entrenamiento

AMK-MFT se organiza en cuatro capas segun el diagrama del autor: un cerebro NanoBit para texto, razonamiento y escritura (con memoria y base de conocimiento en RAG lexico separadas); una capa de orquestacion de agentes MCP + CLI (planificador, politica, registro de herramientas, ejecutor seguro con auditoria, timeouts y cancelacion); modulos especialistas conmutables de forma independiente (generacion de imagen, vision y seguimiento); y una capa de comunicacion y sincronizacion remota con manifiestos firmados, descargas reanudables y transporte REST, WebSocket o MCP, con enfoque local-first.

El entrenamiento se basa en un esquema hibrido de LoRA mas entrenamiento selectivo de capas, modulos y tensores, con enrutado de datasets, puertas de evaluacion, exportacion de adaptadores y empaquetado UMNF/MNR propio. La model card menciona correcciones recientes en el enmascarado de etiquetas del `ChatDataset` (los tokens de prompt se marcan con `-100` y la perdida se calcula solo sobre la respuesta del asistente) y compatibilidad de tipos con `transformers` 4.x/5.x. No se detallan volumenes de tokens de entrenamiento, composicion del corpus ni si se aplico RLHF o DPO. El autor indica que se han ejecutado 216 pruebas con 1 omitida.

## Capacidades

- Generacion de texto, razonamiento y escritura: chat, instrucciones, resumen, redaccion, borradores, reescritura, JSON estructurado y planificacion. Segun el autor, se trata de un cerebro simulado ("mock brain") con un checkpoint de referencia diminuto, no de un modelo BitNet real.
- Agente MCP + CLI: esquemas de herramientas, permisos, confirmacion, timeouts, cancelacion, auditoria, ejecutor seguro con lista blanca y planes multi-paso (planificar, invocar herramienta, inspeccionar, respuesta final).
- Generacion y edicion de imagenes: solo contrato e interfaz; el proveedor PNG real es simulado (mock determinista), con gestion de trabajos, progreso, cancelacion y metadatos. Un backend real no esta implementado.
- Vision por camara: contrato de permiso explicito, estado activo visible y procesamiento local de fotogramas con proveedor de deteccion escenica simulado. El scaffold de Android CameraX no esta construido.
- Seguimiento de objetos y movimiento: rastreador IoU con identificadores estables, indicadores de movimiento, historial de trayectorias, pose/gesto simulados y metricas de FPS, latencia y memoria.
- Comunicacion y sincronizacion remota: manifiestos firmados, comprobacion de versiones, resolucion de dependencias, descarga por rangos con reanudacion, verificacion SHA-256, autenticacion de dispositivos y estado offline local-first.
- Capacidades multilingues: limitadas a los idiomas declarados, ingles y birmano.
- Servidor de demostracion: chat FastAPI con streaming SSE, cancelacion y watchdog de inactividad.

## Casos de uso

- Ajuste fino modular de modelos existentes: el paquete permite seleccionar capas, modulos y tensores concretos con LoRA hibrido y reanudar el entrenamiento desde checkpoints, lo que resulta adecuado para experimentos con recursos limitados en CPU o una unica GPU.

- Orquestacion de agentes con herramientas: el planificador mas el ejecutor seguro con lista blanca permite prototipar flujos Plan -> Tool -> Observacion -> Respuesta con auditoria y cancelacion, util como referencia para equipos que disenan agentes con MCP.

- Prototipado de vision por camara en movil: el contrato de permisos, el estado activo visible y el procesado local de fotogramas sirven como base documentada para integrar CameraX en Android, siempre que el desarrollador implemente el detector real que falta.

- Seguimiento de objetos en video: el rastreador IoU con identificadores estables, historial de trayectorias y metricas de FPS, latencia y memoria es aplicable a pruebas de seguimiento en escenarios sinteticos o para validar el pipeline antes de sustituir el detector por uno real.

- Limpieza y preparacion de corpus en birmano: junto al modelo se publica el dataset `amkyawdev/myanmar-llm-data-clean` y el pipeline de limpieza de chat (`amk_mft/dataset/chat_clean.py`), util para equipos que construyan datos de entrenamiento en ese idioma.

- Sincronizacion de artefactos entre dispositivos: los manifiestos firmados, la verificacion SHA-256 y la descarga por rangos reanudable sirven para distribuir pesos o checkpoints entre nodos con conectividad intermitente y enfoque local-first.

- Despliegue de chat con streaming: el servidor FastAPI del directorio `amk_mft/serving/` incluye SSE, cancelacion y watchdog de inactividad, por lo que puede usarse como base para demos de chat sobre el checkpoint de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar; solo indica el estado de las pruebas unitarias (216 superadas, 1 omitida) y describe el cerebro de texto como una referencia simulada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica el numero de parametros del checkpoint de referencia ni su huella en memoria; el repositorio completo ocupa 1,2 GB.
- GPU recomendadas: no especificadas. El diseno es CPU-first con soporte opcional de CUDA, por lo que no depende de una GPU concreta.
- Ajuste en GPU de consumo: no confirmable por falta de datos de parametros; el enfoque de LoRA mas entrenamiento selectivo de tensores esta pensado precisamente para reducir requisitos, pero el autor no da cifras.
- Opciones de despliegue: servidor propio FastAPI con streaming SSE en `amk_mft/serving/`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modulo de seguimiento reporta metricas de FPS y latencia, pero solo sobre una demostracion sintetica y sin valores publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMK-MFT (amkyawdev) | No disponible | No disponible | Paquete modular de ajuste fino LoRA + agente MCP + vision + sincronizacion, estado de referencia | Insignia Apache-2.0 en la model card; no disponible en la ficha de HF | Hugging Face, repo de 1,2 GB |
| BitNet (Microsoft) | No disponible en esta ficha | No disponible | Arquitectura de pesos de 1 bit orientada a inferencia eficiente | No disponible en esta ficha | Implementacion oficial; el autor de AMK-MFT aclara que no es BitNet |
| Nanotron / kits de LoRA estandar | No disponible en esta ficha | No disponible | Libreria de entrenamiento y adaptadores | No disponible en esta ficha | No disponible en esta ficha |

Alternativas concretas de la misma categoria: no disponible en la informacion proporcionada; el autor no ofrece una comparativa frente a otros modelos o frameworks.

## Limitaciones y advertencias

- Estado de referencia: el autor declara explicitamente que se trata de una release de andamiaje, sin inferencia BitNet de produccion y sin afirmar madurez para produccion.
- Componentes simulados: las capacidades de texto y razonamiento usan un cerebro simulado; la generacion de imagenes usa un proveedor PNG determinista; la vision y el seguimiento dependen de proveedores simulados. No hay backend real de difusion, detector ni modelo de pose.
- Sin APK: el scaffold de Android CameraX no esta construido, por lo que no existe aplicacion movil lista para instalar.
- Licencia ambigua: la frente de Hugging Face no declara licencia y la model card muestra una insignia Apache-2.0; conviene verificar el archivo `LICENSE` antes de cualquier uso comercial.
- Alcance de idiomas reducido a ingles y birmano; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: al no haber benchmarks ni evaluaciones publicadas, no es posible caracterizar la fiabilidad del cerebro de texto; los casos de RAG lexico y memoria separada no cambian el estado de referencia.
- Sin datos de parametros, contexto ni cuantizacion: imposible estimar requisitos de memoria, coste por token o comportamiento con secuencias largas.
- Ausencia de actividades comunitarias: 0 descargas y 0 likes en el momento de la ficha; no hay experiencias externas de terceros que validen el funcionamiento.
- Dependencia de pruebas propias: las 216 pruebas superadas son del propio autor y no constituyen evidencia independiente de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/amkyawdev/amk-mft
- Dataset de limpieza en birmano: https://huggingface.co/datasets/amkyawdev/myanmar-llm-data-clean
- Documentacion mencionada en la model card (rutas relativas del repositorio, sin URL absoluta): `docs/SETUP.md`, `docs/CAPABILITIES.md`, `docs/PHASE2_REPORT.md`, `docs/BITNET_KAGGLE.md`, `docs/DEMO_SERVER.md`, `docs/DATASET.md`
- Configuracion del paquete: `pyproject.toml`
- Licencia: `LICENSE`
- Articulo tecnico, repositorio GitHub independiente o demo publica: no disponible
