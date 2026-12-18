# galinilin/BioEmu2-preview-safetensors

## Resumen

BioEmu-2 (preview) es un modelo de difusión de aproximadamente 511 millones de parámetros desarrollado por Microsoft Research, especializado en la generación de ensamblados conformacionales de biomoléculas a nivel de todos los átomos. A diferencia de los modelos de predicción de estructura clásicos que producen un único plegamiento, BioEmu-2 muestrea un conjunto de estructuras plausibles, lo que permite aproximar la distribución de equilibrio de una proteína o complejo. El modelo base es `microsoft/bioemu2` y se distribuye bajo licencia MIT.

El repositorio `galinilin/BioEmu2-preview-safetensors` es una conversión de formato del checkpoint original de Microsoft (un pickle de 2,05 GB con claves `model_ema` y `model_fingerprint`) a safetensors, sin reentrenamiento, cuantización ni modificación de los pesos. Incluye el `config.yaml` original y un `bundle.json` con hashes y procedencia. La conversión mantiene los mismos 1.962 tensores y 511.684.547 parámetros, y produce muestras bit-idénticas al checkpoint original.

La relevancia actual radica en que BioEmu-2 amplía el alcance de la predicción estructural hacia complejos multicadena, ligandos y ácidos nucleicos, y hacia la propagación temporal de estructuras, todo dentro de un pipeline de investigación abierto y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (score model) con kernel fused cuequivariance para triangle-update |
| Parametros totales | 511.684.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de estructura molecular, no de texto) |
| Tipos de cuantizacion | No disponible; la cuantizacion de pesos no es compatible con el kernel fused actual |
| Idiomas soportados | No disponible (modelo de biomoléculas, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de conversión); checkpoint original en pickle `.ckpt` |

## Arquitectura y entrenamiento

BioEmu-2 es un modelo de difusión que actúa como score model para muestrear ensamblados conformacionales de biomoléculas. Emplea un kernel fused de cuequivariance para la actualización de triángulos, lo que impone restricciones sobre la cuantización: los pesos empaquetados en 4 bits rompen la aserción del kernel, la ruta de activaciones en 8 bits falla en cublasLt en las matmuls anchas, y convertir todo el modelo a bf16 choca con rutas fp32 dentro de los kernels. El checkpoint distribuido corresponde a los pesos EMA (`model_ema`) con 1.962 tensores y un `model_fingerprint` registrado en `bundle.json`.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Microsoft no ha publicado aún un paper ni una citación formal para BioEmu-2; la versión del paquete es `0.1.0rc0`. La inferencia requiere un alineamiento múltiple de secuencias (MSA) obtenido del servidor público ColabFold y una GPU NVIDIA con capacidad de cómputo 7.5 o superior para la build de CUDA 13.

## Capacidades

- Muestreo de ensamblados conformacionales de equilibrio a nivel de todos los átomos para biomoléculas.
- Manejo de complejos multicadena, ligandos y ácidos nucleicos.
- Predicción de estructura para complejos con ligandos o ácidos nucleicos.
- Propagación temporal de estructuras (dinámica conformacional) según documenta el proyecto upstream.
- API de muestreo `sample_equilibrium` sobre objetos `System` construidos desde PDB.
- Soporte de precisión mixta `bf16-mixed` (por defecto) y `32-true`.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en dinámica conformacional de proteínas: usar `sample_equilibrium` para generar múltiples conformaciones de una proteína a partir de su PDB y MSA, obteniendo una aproximación de la distribución de equilibrio en lugar de un único plegamiento.
- Predicción de estructuras de complejos con ligandos: el modelo acepta ligandos y ácidos nucleicos, por lo que puede emplearse para hipótesis estructurales de complejos proteína-ligando en fases tempranas de descubrimiento.
- Propagación temporal de estructuras: el proyecto upstream documenta la propagación de estructuras en el tiempo, útil para estudiar transiciones conformacionales.
- Validación de hipótesis estructurales en pipelines de investigación: generar ensamblados y comparar estadísticas conformacionales con datos experimentales (RMN, crio-EM) como paso previo a la experimentación.
- Integración en flujos de trabajo con GPU de gama media: con `bf16-mixed` el modelo cabe en una T4 de 16 GB (pico de 5,06 GiB para un sistema de 214 residuos), lo que permite ejecutar experimentos en infraestructura accesible.
- Reproducibilidad y auditoría de checkpoints: el repositorio safetensors con `bundle.json` (hashes, fingerprint, estadísticas de tensores) facilita la verificación de integridad y la carga reproducible en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Sí se documentan mediciones de la conversión: en una Colab T4, las coordenadas generadas para PDB 1AKE (1.655 átomos, 2 conformaciones, semilla 1, `bf16-mixed`, incluyendo MSA de ColabFold) fueron bit-idénticas al checkpoint original, con diferencia absoluta máxima de 0,0 nm en ambos frames. La carga de pesos tarda 0,8 s desde safetensors frente a 2,7 s desde el pickle. El pico de memoria GPU fue de 5,06 GiB con `bf16-mixed` y 7,35 GiB con `32-true`, con tiempos de pared de 116 s y 117 s respectivamente.

## Requisitos de hardware

- VRAM estimada: 5,06 GiB de pico con `bf16-mixed` para un sistema de 214 residuos; 7,35 GiB con `32-true`.
- GPU recomendadas: Microsoft nombra una A100 de 80 GB como la GPU más pequeña que probó; el README del repositorio lista la T4 entre las GPUs soportadas, y la medición anterior se realizó en una T4 de 16 GB.
- Cabe en GPU de consumo: sí, en una T4 de 16 GB con `bf16-mixed`; no hay datos para RTX 4090 u otras consumer GPU en la información disponible.
- Opciones de despliegue: el paquete `bioemu2` (`pip install ".[cuda]"`, requiere `torch>=2.11,<2.14`) con `bioemu2.load_model()` o el script `load_bioemu2.py` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 116 s de tiempo de pared para el sistema de 214 residuos en T4 con `bf16-mixed`; no hay más datos de throughput.
- Requisito de red: la inferencia necesita acceso al servidor público ColabFold para el MSA y a RCSB para la entrada PDB.
- Capacidad de cómputo: NVIDIA GPU con compute capability 7.5 o superior para la build de CUDA 13.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de difusión para ensamblados conformacionales de biomoléculas) con datos de parámetros, contexto, rendimiento o licencia para establecer una comparativa.

## Limitaciones y advertencias

- Es una versión preview (paquete `0.1.0rc0`) sin paper publicado ni citación formal.
- Microsoft lista limitaciones no caracterizadas: dependencia del MSA, sesgo hacia la distribución de entrenamiento, ensamblados sin calibrar, alcance limitado de ligandos y de complejos grandes.
- Las estructuras generadas son hipótesis computacionales, no mediciones experimentales.
- No validado para uso clínico ni diagnóstico, y fuera de alcance para el diseño de agentes biológicos peligrosos.
- La cuantización de pesos no está disponible: los kernels fused consumen los pesos de proyección en bruto y rompen con pesos empaquetados en 4 bits; la ruta de activaciones en 8 bits falla en cublasLt; convertir todo a bf16 choca con rutas fp32 de los kernels. Debe usarse el argumento `precision` del paquete.
- La carga desde safetensors usa `_InferenceModel`, que es API privada; si una versión futura la cambia, debe usarse `bioemu2.load_model()` sobre el checkpoint original.
- La inferencia requiere red (MSA de ColabFold y entrada de RCSB) y GPU NVIDIA con compute capability 7.5 o superior.
- El repositorio es una conversión de formato de terceros (galinilin); los pesos permanecen bajo la licencia MIT de Microsoft (véanse `LICENSE` y `NOTICE`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/galinilin/BioEmu2-preview-safetensors
- Modelo base en Hugging Face: https://huggingface.co/microsoft/bioemu2
- Repositorio de código BioEmu-2: https://github.com/microsoft/bioemu2
- Perfil del autor de la conversión: https://huggingface.co/galinilin
