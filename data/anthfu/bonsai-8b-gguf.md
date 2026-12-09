# anthfu/Bonsai-8B-gguf

## Resumen

Bonsai-8B-gguf es un repositorio alojado en Hugging Face bajo el identificador `anthfu/Bonsai-8B-gguf`. Por el nombre y la etiqueta `llama` se deduce que se trata de una conversión a formato GGUF de un modelo de la familia Llama con aproximadamente 8000 millones de parámetros, presumiblemente orientada a inferencia en CPU o en GPUs de consumo mediante llama.cpp u otras herramientas compatibles con GGUF.

Sin embargo, la model card no contiene ninguna documentación técnica del modelo. El repositorio ha sido marcado como «Reserved by CyberIncidents» y la propia model card indica que el espacio se utiliza para el seguimiento e investigación de incidentes de ciberseguridad en Hugging Face, y que anteriormente fue empleado por un actor malicioso. Es decir, no se trata de un modelo publicado de forma legítima por su autor original, sino de un repositorio intervenido.

Por este motivo, la ficha no puede aportar datos verificados sobre arquitectura, entrenamiento, licencia o rendimiento. Toda la información que se ofrece a continuación se limita a lo que puede inferirse del identificador y de las etiquetas, y se marca explícitamente como «no disponible» todo aquello que no consta. Se recomienda precaución: descargar pesos de un repositorio reservado por incidentes de seguridad conlleva riesgos de integridad y de procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta `llama` sugiere familia Llama, sin confirmar) |
| Parametros totales | no disponible (el nombre indica 8B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el sufijo `gguf` indica formato GGUF, sin detallar niveles Q4/Q5/Q8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (por el nombre del repositorio); no se confirma la presencia de safetensors ni de otros formatos |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura del modelo en la model card. La etiqueta `llama` apunta a un transformer decoder-only de la familia Llama, y el sufijo `-gguf` indica que los pesos estarían en el formato de llama.cpp, pero no se documenta el número de capas, la dimensión oculta, el tipo de atención ni si emplea alguna variante como GQA. Tampoco consta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de ajuste supervisado, RLHF o DPO.

El repositorio, además, no es una publicación original: la model card lo describe como un espacio reservado por CyberIncidents para investigación de incidentes, previamente usado por un actor malicioso. Esto implica que cualquier afirmación sobre el proceso de entrenamiento carecería de respaldo y que los pesos podrían haber sido manipulados o no corresponder al modelo que sugiere el nombre.

## Capacidades

- No se documentan capacidades específicas en la model card.
- Por el nombre y la etiqueta `llama` podría esperarse generación de texto y razonamiento básico, pero no hay confirmación.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta información sobre capacidades multilingües.
- No consta ningún modo especial (thinking mode, visión, audio).

## Casos de uso

- No es posible recomendar casos de uso concretos: el repositorio está reservado por un equipo de investigación de incidentes y no se ofrece documentación funcional del modelo.
- Cualquier uso en producción requeriría primero verificar la procedencia e integridad de los pesos, algo que la propia model card desaconseja implícitamente.
- La única aplicación razonable del repositorio, tal como está descrito, es la consulta forense por parte del equipo que lo ha reservado.
- No se debe emplear como base para fine-tuning, destilación ni evaluación comparativa sin un análisis previo de seguridad.
- No se debe integrar en pipelines de CI/CD ni en servicios de atención al cliente sin garantías de integridad.
- No se debe redistribuir ni citar como referencia de un modelo Llama-8B oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de ~8B en GGUF cabría esperar rangos orientativos de 5-6 GB en Q4 y 8-9 GB en Q8, pero no se confirma el número de parámetros ni la cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependería del tamaño real y de la cuantización.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp, Ollama y LM Studio, y potencialmente con vLLM si se convierte; no obstante, no se recomienda desplegar pesos de procedencia no verificada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se puede establecer una comparativa fiable porque no se confirman parámetros, contexto, licencia ni rendimiento del modelo, y porque el repositorio no es una publicación original.

## Limitaciones y advertencias

- Repositorio reservado por CyberIncidents por un incidente de seguridad: los pesos podrían haber sido manipulados o no corresponder al modelo que sugiere el nombre.
- Ausencia total de model card técnica: no hay información sobre arquitectura, datos, licencia ni evaluación.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido.
- Riesgo de alucinación y de comportamiento impredecible no evaluado, al no existir benchmarks ni documentación.
- Riesgo de integridad del archivo GGUF: los formatos serializados pueden contener cargas maliciosas si no se verifican hashes y procedencia.
- No apto para producción ni para investigación que requiera trazabilidad, salvo análisis forense por parte del equipo que lo ha reservado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anthfu/Bonsai-8B-gguf
- Perfil del equipo que reserva el repositorio: https://huggingface.co/CyberIncidents
