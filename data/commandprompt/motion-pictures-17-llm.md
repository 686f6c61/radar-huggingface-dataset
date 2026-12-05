# CommandPrompt/motion-pictures-17.llm

## Resumen

`CommandPrompt/motion-pictures-17.llm` no es un modelo de lenguaje en el sentido convencional: es un paquete de distribución con extensión `.llm` (formato `llm/1`, versión 0.3.1) que encapsula una película de 11,6 segundos renderizada a partir de mallas 3D generadas con Hunyuan3D-2. El autor, CommandPrompt, lo publica bajo la librería `ae-llm` con el objetivo de atar criptográficamente los artefactos que componen la obra (vídeo, malla de entrada, ficheros de recibo) mediante hashes SHA-256 verificables.

El paquete incluye un vídeo `film17.mp4` (540x960, 24 fps), la malla de entrada fijada `melody_h3d_white.glb` y un `ledger.jsonl` con los recibos `LLM://PROPOSE` y el sello `LLM://SEAL` del principal, fechado el 4 de diciembre de 2026. Dos verificadores independientes (en C99 y Rust) aceptan el paquete. No hay pesos de red neuronal, tokenizador ni configuración de inferencia: el repositorio ocupa 0,0 GB y no declara pipeline.

Es relevante como ejemplo de empaquetado verificable de artefactos generativos, no como modelo desplegable. Cualquier evaluación de capacidades lingüísticas, contexto o benchmarks carece de sentido aquí, y así se refleja en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no contiene una red neuronal; es un contenedor `llm/1` con artefactos multimedia y recibos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el paquete; las salidas de Hunyuan3D-2 quedan sujetas a la Tencent Hunyuan3D-2 Community License |
| Formato de pesos | no disponible (el artefacto es `.llm` con vídeo MP4 y malla GLB empaquetados; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El paquete `llm/1` es un contenedor firmado que agrupa: el fichero `motion-pictures-17.llm` (sha256 `f3b5c084...33f246`), el vídeo `film17.mp4` (sha256 `ab68c8e8...f0734`) y la malla de entrada fijada `melody_h3d_white.glb` (sha256 `32466077...2cca1c`). El render se ejecutó dos veces y produjo bytes idénticos, lo que indica determinismo en el pipeline de renderizado.

La generación de mallas se realizó con Hunyuan3D-2 mediante el endpoint `/shape_generation`, con los parámetros `dit-v2-0`, `steps 50`, `guidance 5.5`, `seed 1234` y `octree 384`. No se documenta entrenamiento, dataset, RLHF ni DPO porque el paquete no entrena nada: solo referencia la salida de un modelo de terceros.

## Capacidades

- Verificación de integridad: dos verificadores independientes (C99 y Rust) aceptan el paquete y devuelven `ACCEPT motion-pictures-17 llm/1 0.3.1`.
- Empaquetado reproducible: el render se ejecutó dos veces con bytes idénticos.
- Trazabilidad mediante `ledger.jsonl`, que contiene el recibo `LLM://PROPOSE` y el sello `LLM://SEAL` del principal (2026-12-04).
- Generación de mallas 3D delegada a Hunyuan3D-2 (no es capacidad del propio paquete).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no hay modelo subyacente.

## Casos de uso

- Auditoría de procedencia de artefactos generativos: un tercero puede recalcular los SHA-256 de `film17.mp4` y `melody_h3d_white.glb` y comprobar que coinciden con los declarados en el paquete antes de aceptar la obra.
- Reproducibilidad de pipelines de render: dado que el render produjo bytes idénticos en dos ejecuciones, sirve como caso de referencia para validar cadenas de render deterministas.
- Verificación de firmas en entornos de integración continua: los verificadores en C99 y Rust pueden incorporarse a un pipeline que rechace paquetes `.llm` cuya firma no valide.
- Trazabilidad de decisiones con principal humano: el `ledger.jsonl` con `LLM://PROPOSE` y `LLM://SEAL` permite reconstruir quién propuso y quién selló el artefacto, útil en flujos con autoridad `HUMAN://ROOT`.
- Ejemplo docente de formato de empaquetado firmado: sirve para ilustrar la diferencia entre integridad (firma) y autorización (clave de release frente a clave de test).
- Conservación de artefactos 3D con licencia de terceros: el paquete documenta explícitamente que las salidas de Hunyuan3D-2 quedan bajo la Tencent Hunyuan3D-2 Community License, lo que facilita el cumplimiento al redistribuir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete no contiene un modelo evaluable con MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos de red neuronal que cargar.
- GPU recomendadas: no aplica para el paquete. La generación de mallas con Hunyuan3D-2 se ejecutó en una máquina aarch64, sin que se detalle la GPU empleada.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: verificadores propios en C99 y Rust; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no hay modelo.
- Latencia y throughput: no disponibles. El render del vídeo de 11,6 s se ejecutó dos veces con resultado determinista, pero no se publican tiempos.

## Comparativa con modelos similares

No disponible. No se conocen paquetes comparables de formato `llm/1` con artefactos multimedia y recibos verificables en la información proporcionada, y la comparación con modelos de lenguaje no procede.

## Limitaciones y advertencias

- El paquete está firmado con una clave de TEST (`test.pub`), no con una clave de release: la firma garantiza integridad, no autorización.
- La autoridad declarada es `HUMAN://ROOT`; sin esa raíz de confianza, el sello `LLM://SEAL` no aporta garantía adicional.
- Las salidas 3D derivadas están sujetas a la Tencent Hunyuan3D-2 Community License, con las restricciones que esa licencia imponga para uso comercial.
- La licencia del propio paquete `.llm` no está declarada en la información disponible.
- No hay modelo de lenguaje: cualquier expectativa de generación de texto, razonamiento o tool calling es infundada.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes, lo que sugiere un artefacto de prueba más que un recurso estable para producción.
- La fecha de creación (2026-12-04) y la del sello coinciden; conviene verificar la cadena de custodia antes de confiar en el `ledger.jsonl` en un entorno real.

## Enlaces

- Hugging Face: https://huggingface.co/CommandPrompt/motion-pictures-17.llm
- Hunyuan3D-2 (modelo empleado para generar las mallas): no se proporciona enlace en la información disponible.
- Repositorios de los verificadores C99 y Rust: no disponibles en la información proporcionada.
- Documentación del formato `llm/1`: no disponible en la información proporcionada.
