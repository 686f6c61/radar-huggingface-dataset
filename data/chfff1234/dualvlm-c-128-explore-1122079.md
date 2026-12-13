# chfff1234/dualvlm-c-128-explore-1122079

## Resumen

DualVLM V1 (checkpoint de exploración C-128, job 1122079) es un conjunto de pesos de investigación publicado por el usuario chfff1234 en Hugging Face. No se trata de un modelo completo, sino de un paquete de adaptadores y parámetros (LoRA de rango 8 en las 30 primeras capas más dos capas finales en FP32) que se cargan sobre el modelo base empero-ai/Qwen3.8-9B-Distill (revisión 0934f3d). El conjunto suma 867.239.296 parámetros repartidos en 346 tensores, con un tamaño de repositorio de 3,5 GB.

El propósito declarado es la integración de interfaces entre dos variantes de la arquitectura: una "V2" con puente fijo (fixed bridge) y una "V3" con compuerta dinámica (dynamic gate). El autor indica explícitamente que estos pesos son de exploración y que la comparación formal entre las tres variantes se publicará por separado una vez el equipo confirme los datos. Por tanto, no es un modelo listo para producción ni un checkpoint evaluado.

La relevancia es limitada y acotada al contexto de un equipo concreto: sirve para validar que el cargador, las firmas de las funciones y los flujos de carga funcionan sobre el base Qwen3.8-9B-Distill. No hay model card con idiomas, licencia, benchmarks ni pipeline declarados, y las descargas y likes son cero en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-9B-Distill, implementación `qwen3_5` de Transformers) con adaptadores LoRA y puente/compuerta personalizados |
| Parámetros totales | 867.239.296 parámetros en el paquete de pesos (346 tensores); el total efectivo depende del modelo base |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; LoRA rank 8 y capas finales FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`experts.safetensors`) más código Python (`architecture.py`, `dual_qwen35.py`, `bridge.py`, `v3_gate.py`, `load_experts.py`) |

## Arquitectura y entrenamiento

El paquete se compone de un modelo base Qwen3.8-9B-Distill sobre el que se aplican dos rutas de expertos ("A" y "B") que comparten el mismo archivo `experts.safetensors`. Cada ruta contiene LoRA de rango 8 en las 30 primeras capas y parámetros completos en FP32 en las dos últimas capas. Sobre la capa 16 se inserta un puente (bridge) que, en la variante V2, es fijo, y en la V3 es una compuerta dinámica (`v3_gate.py`). El puente y la compuerta se inicializan en el receptor y la capa final se promedia con pesos iguales.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor menciona que el entrenamiento se ejecutó en H100 de 80 GB y que el entorno de referencia es PyTorch 2.14.0, Transformers 5.27.0, Accelerate 1.16.0 y safetensors 0.8.0. Los checkpoints originales de entrenamiento, el optimizador, el estado aleatorio y las muestras de entrenamiento se conservan en el entorno del proyecto y no se distribuyen. La innovación técnica destacable es el mecanismo de puente/compuerta entre dos rutas de expertos, pero no hay documentación pública sobre su funcionamiento interno más allá del código incluido.

## Capacidades

- Carga y ejecución de una pasada forward corta sobre texto para verificar la integración de interfaces (el script imprime `OK` y el recuento de parámetros).
- Tres modos de carga: `fixed` (V2, puente fijo), `dynamic` (V3, compuerta dinámica) y `v1` (sin puente).
- Verificación de integridad de archivos mediante `--verify-only` y comprobación de sumas SHA256 (`SHA256SUMS`).
- Capacidad de generación de texto, razonamiento, código o matemáticas: no disponible (no se documenta; depende del modelo base Qwen3.8-9B-Distill, del que no se aportan detalles en esta ficha).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Validación de integración de interfaces: cargar el paquete con `load_experts.py --mode fixed` o `--mode dynamic` sobre el base Qwen3.8-9B-Distill para comprobar que el puente y la compuerta se inicializan correctamente y que la pasada forward devuelve `OK`. Es el uso principal declarado por el autor.
- Verificación de integridad en pipelines de CI: usar `--verify-only` y `sha256sum -c SHA256SUMS` para asegurar que los pesos descargados coinciden byte a byte con el snapshot de entrenamiento antes de cualquier prueba.
- Reproducción del entorno de referencia: fijar PyTorch 2.14.0, Transformers 5.27.0, Accelerate 1.16.0 y safetensors 0.8.0 en un contenedor para replicar las condiciones del job 1122079.
- Comparación controlada de variantes: ejecutar el mismo prompt corto en los modos `v1`, `fixed` y `dynamic` para observar diferencias de comportamiento entre la ruta sin puente y las dos variantes con puente/compuerta.
- Desarrollo de puentes personalizados: implementar un `verify()` y un `load_into(model)` propios sobre un modelo compatible con el grupo C, cargando solo los parámetros de los dos expertos.
- Auditoría de exportación: inspeccionar `export.json` para revisar la versión del base, los resúmenes de pesos y código, la configuración de entrenamiento y el entorno de exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el paquete de pesos ocupa unos 3,47 GB y requiere al menos 3,5 GB de espacio libre, pero el modelo base Qwen3.8-9B-Distill (9B) debe residir también en memoria, por lo que el requisito real es sustancialmente mayor.
- GPU recomendadas: el entrenamiento se realizó en H100 de 80 GB según la model card; para inferencia no se especifica.
- ¿Cabe en GPU de consumo? No disponible; depende del base de 9B y de la cuantización aplicada, que no se documenta.
- Opciones de despliegue: el paquete se carga mediante el script propio `load_experts.py` con Python 3.9 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Pesos de exploración: el autor los marca explícitamente como `v1_explore` y advierte de que la comparación formal se publicará por separado tras confirmar los datos del equipo.
- No es un modelo autónomo: requiere el base empero-ai/Qwen3.8-9B-Distill en la revisión 0934f3d y los archivos de tokenizador y procesador, que no se incluyen.
- Licencia no declarada: no se especifica licencia, por lo que no hay autorización explícita para uso comercial.
- Idiomas no declarados: no se indica qué idiomas soporta el paquete.
- Sin benchmarks ni evaluación pública: no hay métricas que permitan estimar calidad, sesgos o tasa de alucinación.
- Dependencia de código personalizado: los archivos `architecture.py`, `dual_qwen35.py`, `bridge.py` y `v3_gate.py` deben coincidir byte a byte con el snapshot de entrenamiento; cualquier divergencia invalida la carga.
- Estado de entrenamiento incompleto: el optimizador, el estado aleatorio y las muestras no se distribuyen, por lo que no es posible reanudar el entrenamiento desde este paquete.
- Cero descargas y cero likes: no hay evidencia de uso por parte de la comunidad.
- Restricciones de acceso: la descarga original se realiza desde el sistema de archivos del "港科广三期" (HKUST-GZ, fase 3) con una cuenta autorizada, no desde el repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chfff1234/dualvlm-c-128-explore-1122079
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill/tree/0934f3d
- Repositorio del proyecto (documento de coordinación V3 9B): https://github.com/chfff123/DualVlm/blob/f339263f88528e4719daa2d536f242ccc66b0a24/v3_9b/STAGE2_PROPOSAL_REVIEW.md#L23-L24
