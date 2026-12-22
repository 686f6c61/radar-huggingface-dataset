# Hrithik86/agentic-forcasting-lora1

## Resumen

`Hrithik86/agentic-forcasting-lora1` es un repositorio de adaptadores LoRA (PEFT) para predicción de series temporales, no un modelo completo. Contiene diez adaptadores congelados entrenados sobre cinco conjuntos de datos, con dos revisiones de modelos base distintos: Chronos-2 y TimesFM-3. Los pesos base no se incluyen en el repositorio; el autor indica que deben obtenerse por separado y que cada adaptador está vinculado a una revisión concreta del modelo base, documentada en un `metadata.json` por adaptador.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato safetensors bajo la librería `peft`. La licencia declarada es `other` con nombre `base-model-terms-apply`: el autor no otorga una licencia nueva y remite a los términos de los modelos base, señalando explícitamente que los adaptadores sobre TimesFM quedan sujetos a los términos de investigación y uso no comercial de Google.

Su relevancia es acotada: se trata de un artefacto experimental de un autor individual, con 0 descargas y 0 likes en el momento de la consulta, orientado a un flujo de trabajo muy específico (evaluación de predicción con selección de época e inicio de historial) y no a uso general. La información disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos base de series temporales: Chronos-2 y TimesFM-3 |
| Parametros totales | No disponible (el repositorio contiene solo adaptadores; el tamaño de los modelos base no se indica) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea numérica de series temporales, no lingüística) |
| Licencia | `other` / `base-model-terms-apply`; los adaptadores sobre TimesFM quedan sujetos a los términos de investigación y uso no comercial de Google |
| Formato de pesos | safetensors (adaptadores PEFT); los pesos base no se incluyen |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: son adaptadores LoRA de bajo rango que se aplican sobre dos familias de modelos base de predicción de series temporales, Chronos-2 y TimesFM-3. El autor indica que hay diez adaptadores congelados para cinco conjuntos de datos, con revisión de modelo base y trazabilidad completa registradas en cada `metadata.json`. No se especifica el rango de LoRA, los módulos objetivo, ni la arquitectura interna de los modelos base.

En cuanto al entrenamiento, la model card indica que los objetivos de entrenamiento llegan hasta 2023 y que la selección de época usa 2024–2025. La selección del inicio de historial utiliza SQL `test_original` hasta el 2026-12-01; el autor advierte que ese periodo es datos de selección y no una prueba final imparcial, y que la evaluación en vivo nueva debe restringirse a fechas de ejecución y objetivos posteriores. También se indica que se usó el historial de instantáneas del repositorio, sin covariables. No se detallan el número de tokens, la composición del dataset, ni si hubo ajuste por refuerzo o preferencias.

## Capacidades

- Predicción de series temporales mediante adaptadores LoRA específicos por tarea y por conjunto de datos.
- Aplicación sobre dos modelos base distintos: Chronos-2 y TimesFM-3, cada uno con su revisión fijada.
- Carga mediante la librería PEFT y un cargador nativo propio (`af/lora.py`) con manifiesto de selección (`configs/lora/selected.json`).
- Trazabilidad por adaptador a través de `metadata.json`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta ningún modo de razonamiento ni etiquetas think.

## Casos de uso

- Predicción de series temporales por conjunto de datos: cada adaptador está entrenado para un dataset concreto y debe usarse con ese dataset; el autor prohíbe sustituir el adaptador de un dataset por el de otro.
- Evaluación controlada de modelos base: el repositorio permite comparar Chronos-2 y TimesFM-3 con adaptadores específicos manteniendo fija la revisión del modelo base mediante un commit de Hugging Face fijado (nunca `main`).
- Reproducción de experimentos de selección de época e inicio de historial: los datos de selección (2024–2025 para épocas, hasta 2026-12-01 para inicio de historial) permiten replicar el protocolo descrito, siempre que se trate como selección y no como prueba final.
- Investigación académica sobre adaptación de bajo rango en modelos de series temporales: el tamaño reducido del repositorio (0,1 GB) y el formato PEFT facilitan inspeccionar los adaptadores y su configuración.
- Integración en pipelines de evaluación en vivo: el autor restringe la evaluación nueva a fechas de ejecución y objetivos posteriores al periodo de selección, lo que encaja en un flujo de validación temporal hacia adelante.
- Uso interno no comercial con TimesFM: los adaptadores sobre TimesFM-3 quedan bajo los términos de investigación y uso no comercial de Google, por lo que solo son aptos para entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para los adaptadores: no disponible; el repositorio pesa 0,1 GB, pero los modelos base (Chronos-2 y TimesFM-3) no se incluyen y su huella no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT y el cargador nativo del repositorio `agentic-forecasting/agentic-forecasting` (`af/lora.py`), con un commit de Hugging Face fijado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hrithik86/agentic-forcasting-lora1 | Adaptadores LoRA sobre Chronos-2 y TimesFM-3 | No disponible | No disponible | `other` / términos del modelo base | Hugging Face, 0 descargas |
| Chronos-2 (modelo base) | Modelo de series temporales | No disponible en la informacion | No disponible | No disponible en la informacion | Referenciado como base, no incluido |
| TimesFM-3 (modelo base) | Modelo de series temporales | No disponible en la informacion | No disponible | Términos de investigación y uso no comercial de Google | Referenciado como base, no incluido |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado Chronos-2 o TimesFM-3 y fijar un commit concreto de Hugging Face; el autor indica explícitamente no usar `main`.
- Los adaptadores no deben fusionarse en el modelo base ni intercambiarse entre conjuntos de datos.
- El periodo usado para seleccionar el inicio de historial (hasta 2026-12-01) es datos de selección, no una prueba final imparcial; cualquier evaluación nueva debe limitarse a fechas y objetivos posteriores.
- Los adaptadores sobre TimesFM-3 están sujetos a los términos de investigación y uso no comercial de Google; el uso comercial no está permitido por los términos citados.
- La licencia `other` con nombre `base-model-terms-apply` no concede derechos adicionales; hay que verificar las licencias de ambos modelos base.
- El repositorio no documenta sesgos, tasas de alucinación, límites de contexto ni cobertura lingüística.
- Estado del artefacto: 0 descargas y 0 likes, sin evidencia pública de validación por terceros.
- El nombre del repositorio contiene una errata ("forcasting"), lo que puede dificultar su localización.

## Enlaces

- Hugging Face: https://huggingface.co/Hrithik86/agentic-forcasting-lora1
- Repositorio del cargador y manifiesto de selección citado en la model card: `agentic-forecasting/agentic-forecasting`, archivos `configs/lora/selected.json` y `af/lora.py` (no se proporciona URL directa en la información disponible).
