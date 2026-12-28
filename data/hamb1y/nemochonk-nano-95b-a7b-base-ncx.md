# Hamb1y/NemoChonk-Nano-95B-A7B-Base-NCX

## Resumen

NemoChonk-Nano-95B-A7B-Base-NCX es un reempaquetado en formato NimbleChonkXModel (`.ncxmodel`) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario Hamb1y. Se trata de un modelo MoE de 95.000 millones de parámetros totales con 7.000 millones activos, orientado a inferencia de bajo coste en GPU de consumo mediante pesos expertos comprimidos en MXFP4 nativo.

El objetivo del reempaquetado es eliminar el paso de recodificación local y la sobrecarga temporal de disco (~155 GB) que exige el modelo original, ofreciendo los expertos ya precompactados en un formato optimizado para AVX-512 con unidades muertas eliminadas y paleta de escalas. El autor reporta hasta 202 tok/s en GPU Blackwell de 16 GB.

La relevancia inmediata es acotada: el repositorio acumula 2 descargas y 0 likes en el momento de la consulta, el pipeline no está declarado y la única plataforma probada y mantenida es NVIDIA Blackwell. El peso total del repositorio es de 56,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos compartidos y componente MTP |
| Parametros totales | 95B (según denominación del modelo base) |
| Parametros activos | 7B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en MXFP4 nativo; pesos densos en precisión original lossless con soporte runtime `--dense-fp8 on/off` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | Safetensors (`dense.safetensors`, 10,35 GB, 1195 tensores) + contenedor propietario `.ncx` (`experts2.ncx`, 46,51 GB, 14.848 expertos rutados y MTP) + `manifest.ncxmodel`, `params.json`, `tekken.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `mistralai/NemoChonk-Nano-95B-A7B-Preview`: un MoE de 95B parámetros totales con 7B activos por token, que incluye pesos densos, atención, GDP, expertos compartidos, embeddings, `lm_head` y un componente MTP (multi-token prediction). Los pesos no expertos permanecen en su precisión original sin pérdida, mientras que los 14.848 expertos rutados y MTP están almacenados en MXFP4 nativo.

La contribución de este repositorio no es el entrenamiento sino el reempaquetado. Los expertos se precompactan en el formato exacto de NimbleChonk, con eliminación de unidades muertas bajo AVX-512 y paleta de escalas, de modo que alimentan directamente tanto el arena de RAM como la VRAM de la GPU. No se dispone de información sobre el proceso de entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si se aplicó RLHF, DPO o técnicas equivalentes. Tampoco se documentan innovaciones de decodificación especulativa más allá de la presencia del componente MTP.

## Capacidades

- Generación de texto en modelos de tipo base, sin ajuste instructivo declarado.
- Razonamiento y generación de código: capacidad esperable por el linaje Mistral 5, pero no documentada ni verificada en la model card.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponibles; el campo de idiomas del repositorio está vacío.
- Capacidad especial: predicción multi-token (MTP) presente en los pesos expertos; el tokenizador se distribuye como `tekken.json`.
- Aceleración específica: ruta de ejecución AVX-512 con eliminación de unidades muertas y paleta de escalas para los expertos MXFP4.

## Casos de uso

- Inferencia local en GPU Blackwell de 16 GB: el modelo está diseñado para ejecutarse en tarjetas de consumo Blackwell con los expertos ya precompactados, sin necesidad de recodificar los 56,9 GB del repositorio en disco local.
- Integración en el servidor NimbleChonk: el flujo `nimblechonk serve` carga directamente `manifest.ncxmodel` y `dense.safetensors`, adecuado para prototipado de infraestructura de inferencia de bajo nivel.
- Evaluación de cuantización MXFP4 en MoE: sirve para medir la pérdida de calidad de los expertos comprimidos a 4 bits frente a los pesos en precisión original, ya que los pesos densos se mantienen sin pérdida.
- Investigación sobre formatos de pesos: el par `dense.safetensors` + `experts2.ncx` permite estudiar el impacto de la compactación por paleta de escalas y eliminación de unidades muertas.
- Pipeline de CI/CD de empaquetado: útil como referencia reproducible para empaquetar otros checkpoints MoE en formato `.ncxmodel`.
- Benchmarks comparativos de rendimiento AVX-512: escenario para medir throughput y latencia en Blackwell con y sin `--dense-fp8`, dado el rango declarado de hasta 202 tok/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento aportado por el autor es un throughput de hasta 202 tok/s en GPU Blackwell de 16 GB, sin especificar modelo de GPU, longitud de contexto ni configuración de cuantización densa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio de 56,9 GB y la afirmación de ejecución en GPU Blackwell de 16 GB implican un esquema de descarga mixta en el que parte de los expertos residen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell con 16 GB de VRAM según el autor; el resto de arquitecturas no están probadas ni mantenidas.
- GPU de consumo: sí, el autor cita 16 GB de VRAM en Blackwell como objetivo principal.
- Opciones de despliegue: servidor `nimblechonk` del repositorio `https://github.com/hamb1y/nimblechonk`, instalación con `./install.sh --setup-pi` y arranque con `nimblechonk serve`. vLLM, llama.cpp, Ollama y TGI no están soportados para el formato `.ncxmodel`.
- Latencia y throughput: hasta 202 tok/s según el autor, sin condiciones de medición detalladas.
- Almacenamiento: se requieren aproximadamente 57 GB para el repositorio; el autor indica que el reempaquetado elimina los ~155 GB de disco temporal que necesita el flujo de conversión local.

## Comparativa con modelos similares

| Modelo | Params totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Base-NCX | 95B / 7B (MoE) | no disponible | 202 tok/s en Blackwell 16 GB (sin benchmarks publicados) | mistral-5-ecosystem-open-weight-license | Repositorio de comunidad, 2 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B (MoE) | no disponible | no disponible | no disponible en la información | Modelo base oficial en Hugging Face |

No se dispone de información suficiente para comparar con alternativas adicionales de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación en un modelo de tipo base: no hay ajuste instructivo declarado y no se documentan evaluaciones de factualidad.
- Idiomas soportados sin especificar: el campo de idiomas del repositorio está vacío, por lo que no se puede asumir cobertura multilingüe.
- Longitud de contexto no documentada: impide planificar usos con ventanas largas.
- Licencia `license: other` asociada a mistral-5-ecosystem-open-weight-license: no se incluyen en la información los términos exactos de uso comercial, por lo que deben revisarse en `LICENSE.md` antes de cualquier despliegue en producción.
- Compatibilidad de hardware muy restringida: solo probado y mantenido en NVIDIA Blackwell; el soporte en otras GPU depende de contribuciones externas.
- Formato propietario `.ncxmodel`: no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración con infraestructuras estándar.
- Repositorio de comunidad con tracción mínima (2 descargas, 0 likes) y actualización posterior al mismo día de creación: sin señal de mantenimiento sostenido.
- Modificación de pesos respecto al base: la cuantización MXFP4 de los expertos introduce pérdida de precisión que conviene validar con evaluaciones propias antes de usar el modelo en producción.
- Origen del modelo base no verificado en la información: la etiqueta `base_model` apunta a un checkpoint de Mistral AI, pero la model card del repositorio de comunidad no incluye detalles de entrenamiento ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hamb1y/NemoChonk-Nano-95B-A7B-Base-NCX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de NimbleChonk: https://github.com/hamb1y/nimblechonk
- Licencia: `LICENSE.md` dentro del repositorio del modelo
