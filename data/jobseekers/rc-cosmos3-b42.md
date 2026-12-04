# JobSeekers/rc-cosmos3-b42

## Resumen

Reality Check Cosmos3-Edge (identificador `JobSeekers/rc-cosmos3-b42`) es un snapshot offline publicado por el usuario JobSeekers que empaqueta un modelo base denominado Cosmos3-Edge junto con un adaptador LoRA y unas cabezas de acción ("action heads") etiquetadas como B42. El repositorio no contiene un modelo entrenado desde cero, sino una distribución compuesta: el modelo base sin modificar se conserva en el directorio `base/`, mientras que los pesos del adaptador se ubican en `adapter/`. El tamaño total del repositorio es de 9,3 GB, lo que sugiere un modelo de escala media con pesos en precisión de 16 bits.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el autor no proporciona información sobre arquitectura, número de parámetros, contexto, idiomas ni datos de entrenamiento. La model card se limita a describir la estructura del repositorio y a remitir a los ficheros de licencia y procedencia del modelo base. La presencia de "action heads" apunta a un uso orientado a robótica, control o agentes encarnados, pero no se confirma en la documentación disponible.

La licencia declarada es OpenMDW 1.1, una licencia de pesos abiertos cuya aplicabilidad comercial debe verificarse en el enlace oficial. No hay descargas ni interacciones registradas, y el repositorio se creó y actualizó en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (base y adaptador) |
| Tamano del repositorio | 9,3 GB |
| Componentes | modelo base en `base/`, LoRA y action heads en `adapter/` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Cosmos3-Edge. El nombre "Cosmos" coincide con la familia de modelos de mundo y generación de vídeo de NVIDIA, pero la información proporcionada no confirma que este repositorio derive de dicha familia ni que el modelo base sea de NVIDIA. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado.

Lo único verificable es la estructura de distribución: un modelo base intacto más un adaptador LoRA y unas cabezas de acción entrenadas o configuradas por el autor del snapshot. La existencia de cabezas de acción es el único indicio técnico sobre el dominio de aplicación, y sugiere un uso en tareas de decisión o control, no solo de generación de texto.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- La presencia de "action heads" sugiere soporte para predicción de acciones en entornos de control o robótica, sin confirmación oficial.
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso.
- No se confirma capacidad multilingüe.
- No se confirma modo de razonamiento explícito, visión, audio ni otras modalidades.

## Casos de uso

- Evaluación de adaptadores LoRA: el repositorio permite cargar el modelo base y aplicar el adaptador B42 para comparar el comportamiento antes y después del ajuste, siempre que se conozca la arquitectura del base.
- Investigación en control y robótica: si las action heads se confirman como cabezas de política, el modelo podría emplearse en experimentos de imitación o planificación en entornos simulados.
- Reproducibilidad de experimentos: al conservar el base intacto en `base/`, el snapshot facilita la auditoría de la procedencia y la comparación entre versiones.
- Despliegue offline en entornos aislados: el empaquetado completo permite su uso sin acceso a red, útil en laboratorios con requisitos de confidencialidad.
- Estudio de licencias de pesos abiertos: sirve como caso práctico para analizar las obligaciones de OpenMDW 1.1 en la redistribución de modelos derivados.
- Base para ajuste adicional: un equipo podría partir del adaptador B42 y continuar el entrenamiento con sus propios datos, sujeto a los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Con un repositorio de 9,3 GB en safetensors, la inferencia en FP16 requeriría del orden de 10 a 12 GB de VRAM solo para pesos, más memoria para activaciones y KV cache.
- GPU recomendadas: no disponibles. Por tamaño, una RTX 4090 (24 GB) o una A100 (40/80 GB) podrían alojar los pesos, pero se desconoce si la arquitectura y las cabezas de acción añaden requisitos adicionales.
- Compatibilidad con GPU de consumo: probable en tarjetas con 16 GB o más si el modelo es de escala media, sin confirmación.
- Opciones de despliegue: no documentadas. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría a partir de la información proporcionada, y el modelo base Cosmos3-Edge no está identificado con suficiente detalle para establecer una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta arquitectura, parámetros, contexto ni idiomas; cualquier uso en producción requiere inspección directa de los ficheros del repositorio.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de validación por parte de la comunidad.
- La licencia se declara como "other" en Hugging Face y remite a OpenMDW 1.1; es imprescindible revisar los términos de uso comercial y las obligaciones de atribución antes de desplegar.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas.
- La procedencia del modelo base debe verificarse en `base/LICENSE`, `base/NOTICE` y `base/ORIGIN.txt`, no incluidos en la información proporcionada.
- El uso de action heads sin documentación sobre el entorno de entrenamiento puede producir comportamientos no validados en entornos reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JobSeekers/rc-cosmos3-b42
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
