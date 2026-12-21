# amkyawdev/amk-mft

## Resumen

AMK-MFT (AMK NanoBit Modular Fine-Tuning Engine) es un paquete de referencia en PyTorch desarrollado por el usuario amkyawdev que propone un marco modular para entrenamiento híbrido con LoRA y entrenamiento selectivo de capas, módulos y tensores, con soporte CPU-first y CUDA opcional. El proyecto se presenta como un scaffold de referencia, no como un modelo de lenguaje entrenado a escala: incluye checkpoint/resume, enrutado de datasets, puertas de evaluación, exportación de adaptadores y empaquetado propio UMNF/MNR.

La versión actual añade seis capacidades declaradas: un "cerebro" de texto y razonamiento denominado NanoBit, un agente MCP + CLI, interfaces de generación y edición de imágenes, visión por cámara, seguimiento de objetos y movimiento, y sincronización remota agnóstica de proveedor. El propio autor aclara que no es BitNet oficial de Microsoft, que no ofrece inferencia BitNet de producción y que no incluye modelos de difusión, detectores, modelos de pose ni APK de Android.

El repositorio en Hugging Face ocupa 0.0 GB, no tiene descargas ni likes, y la model card lo describe explícitamente como "reference / scaffold", con la mayoría de capacidades en estado mock o parcial. Es relevante únicamente como referencia de arquitectura de software para integración de agentes, herramientas y módulos especializados, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el proyecto se describe como paquete PyTorch modular con "NanoBit brain" de referencia; no se especifica arquitectura de red) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y birmano (my) |
| Licencia | Apache-2.0 (según badge de la model card; el campo de licencia del repo figura como no disponible) |
| Formato de pesos | No disponible (el proyecto menciona checkpoints de referencia y empaquetado UMNF/MNR, sin detallar formato de pesos) |

## Arquitectura y entrenamiento

La documentación describe un sistema compuesto por cuatro bloques: un "NanoBit brain" para texto, razonamiento y escritura, con memoria y conocimiento (RAG léxico) separados; una capa de orquestación de agentes basada en MCP y CLI con planificador, política, registro de herramientas y ejecutor seguro con auditoría, timeouts y cancelación; módulos especialistas independientes (generación de imágenes, visión y tracking); y un subsistema de comunicación y sincronización remota con manifiestos firmados, descargas reanudables y transporte REST, WebSocket y MCP.

No se proporcionan datos de entrenamiento: no hay número de tokens, composición del dataset, ni mención a RLHF, DPO u otras técnicas de alineamiento. El proyecto se define como CPU-first con CUDA opcional y soporta entrenamiento híbrido LoRA más selección de capas, módulos y tensores, con checkpoint/resume y exportación de adaptadores. La model card indica que el "brain" es un mock y que el checkpoint de referencia es diminuto, sin ser BitNet.

## Capacidades

- Generación de texto y razonamiento en modo referencia (mock brain): chat, instruct, resumen, redacción, borradores, reescritura, JSON estructurado y planificación.
- Agente MCP + CLI con esquemas de herramientas, permisos, confirmación, timeouts, cancelación, auditoría y ejecutor con lista blanca segura; flujo multi-paso plan → herramienta → inspección → resultado final.
- Generación y edición de imágenes mediante proveedor mock determinista en PNG, con gestión de trabajos, progreso, cancelación y contrato de adaptador HTTPS agnóstico de proveedor. El backend real no está implementado.
- Visión por cámara en estado scaffold: permiso explícito, contrato de estado activo visible, frames solo locales y proveedor mock de escena/detección. El scaffold Android CameraX no está construido.
- Seguimiento de objetos y movimiento: tracker IoU con IDs estables, flags de movimiento, historial de trayectorias, pose/gesto mock y métricas de FPS, latencia y memoria.
- Sincronización remota: manifiestos firmados, comprobación de versiones, resolución de dependencias, reanudación por chunks/rangos, SHA-256, estado offline local-first y autenticación de dispositivo.
- Capacidades multilingües limitadas a inglés y birmano según los metadatos del repositorio.

## Casos de uso

- Prototipado de agentes con herramientas: el componente MCP + CLI permite construir flujos plan → herramienta → inspección → resultado final con permisos, confirmación y auditoría, útil para validar diseños de agentes antes de conectar un LLM real.
- Integración de LoRA y entrenamiento selectivo: el paquete sirve como base para experimentar con entrenamiento híbrido de adaptadores LoRA más selección de capas o tensores, con checkpoint/resume y exportación de adaptadores.
- Pipeline de sincronización de artefactos: el subsistema de manifiestos firmados, verificación SHA-256 y descargas reanudables puede reutilizarse para distribuir checkpoints o adaptadores entre dispositivos con estado offline local-first.
- Demostración de visión y tracking en dispositivo: el tracker IoU con IDs estables y métricas de FPS/latencia/memoria sirve como banco de pruebas para prototipos de seguimiento antes de sustituir el proveedor mock por un detector real.
- Orquestación de módulos especialistas: la arquitectura permite habilitar o deshabilitar de forma independiente generación de imágenes, visión y tracking, útil para validar interfaces y contratos entre módulos.
- Referencia educativa de arquitectura de software para IA: el repositorio documenta patrones de agente, herramientas, permisos, auditoría y sincronización, aprovechable como material de estudio o plantilla de proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta "165 tests passed" en su badge de tests y remite a un informe de verificación (docs/PHASE2_REPORT.md), sin métricas de calidad de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni pesos del modelo).
- GPU recomendadas: no disponible. El proyecto se declara CPU-first con CUDA opcional.
- Compatibilidad con GPU de consumo: no disponible; al no haber pesos publicados no puede determinarse.
- Opciones de despliegue: instalación como paquete Python (`pip install -e '.[dev]'`) y ejecución mediante CLI (`python3 -m amk_mft`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El tracker mock reporta métricas de FPS, latencia y memoria en su demo sintética, pero no se publican valores.

## Comparativa con modelos similares

No disponible. El proyecto no es un modelo de lenguaje entrenado comparable a otros checkpoints de la misma categoría; se trata de un paquete de referencia y scaffold de software, por lo que no existen alternativas directamente equivalentes en parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- El propio autor declara que es una release de referencia y scaffold: no es BitNet oficial de Microsoft y no ofrece inferencia BitNet de producción.
- No incluye modelo de difusión, detector, modelo de pose ni APK de Android; las capacidades de imagen, visión y tracking funcionan solo con proveedores mock.
- El "NanoBit brain" es un mock con un checkpoint de referencia diminuto; no debe esperarse calidad de generación de texto real.
- Riesgo de alucinación: no aplica como modelo de lenguaje entrenado, pero cualquier salida de texto proviene de un mock y no debe tratarse como fiable.
- Idiomas limitados a inglés y birmano según metadatos; sin evaluación de calidad lingüística publicada.
- Licencia: la model card muestra badge Apache-2.0, pero el campo de licencia del repositorio en Hugging Face figura como no disponible; conviene verificar el archivo LICENSE antes de uso comercial.
- El repositorio ocupa 0.0 GB y no tiene descargas ni likes; no hay evidencia de uso en producción ni de mantenimiento activo más allá de la fecha de actualización registrada.
- No se publican parámetros, contexto, cuantizaciones ni benchmarks, lo que impide evaluar su idoneidad para cargas reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amkyawdev/amk-mft
- Documentación de instalación (referenciada en la model card): docs/SETUP.md
- Matriz de capacidades (referenciada en la model card): docs/CAPABILITIES.md
- Informe de verificación (referenciado en la model card): docs/PHASE2_REPORT.md
- Archivo de licencia (referenciado en la model card): LICENSE
