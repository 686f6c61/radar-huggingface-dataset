# lylybig8/Marco-Nano-amh-50k-full-ft

## Resumen

Marco-Nano-amh-50k-full-ft es un checkpoint de ajuste fino completo (full fine-tuning) publicado por el usuario lylybig8 sobre el modelo base lylybig8/Marco-Nano-Base, del que no se ofrece información técnica pública en la documentación disponible. El repositorio se presenta como un archivo auditado del directorio fuente original, e incluye pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando estaban presentes. La etiqueta `qwen3_moe` sugiere que el modelo base emplea una arquitectura Qwen3 de tipo mixture-of-experts, aunque el autor no lo confirma explícitamente en la model card.

El sufijo "amh-50k" apunta a un ajuste sobre datos en amárico con 50 000 ejemplos o pasos, si bien esta interpretación no está verificada por el autor. El modelo se distribuye bajo la etiqueta `multilingual` y `training-checkpoints`, lo que indica que el repositorio funciona más como un archivo de entrenamiento que como un modelo listo para producción. No hay pipeline declarado, ni licencia, ni idiomas oficialmente soportados, ni resultados de evaluación.

Su relevancia actual es limitada para uso directo: se trata de un artefacto de investigación con cero descargas y cero likes, sin model card técnica propia, orientado a quien quiera reproducir o auditar el proceso de ajuste del modelo base. La información disponible no permite determinar parámetros, contexto ni calidad del modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_moe` sugiere transformer MoE de la familia Qwen3, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | no disponible (etiqueta `multilingual`; el sufijo "amh" sugiere amárico, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 32,6 GB, incluye checkpoints y estados de entrenador) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura. La etiqueta `qwen3_moe` asociada al repositorio indica que el modelo base pertenece a la familia Qwen3 en su variante mixture-of-experts, pero no se especifican número de expertos, parámetros totales, parámetros activos ni mecanismo de enrutamiento. Tampoco se detalla la longitud de contexto nativa ni si emplea atención lineal o híbrida.

Respecto al entrenamiento, el autor indica que el repositorio contiene todos los ficheros auditados del directorio fuente, incluidos pesos finales, checkpoints intermedios retenidos y estados de optimizador y trainer cuando existían. El nombre del modelo sugiere un ajuste fino completo sobre 50 000 ejemplos o pasos en amárico, pero no se aportan datos sobre composición del dataset, número de tokens, uso de RLHF/DPO ni hiperparámetros. Se advierte explícitamente de que los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables. Los configs de adaptadores fuente pueden retener rutas de servidor originales, por lo que hay que cargar el repositorio Base público correspondiente de forma explícita.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Por herencia del modelo base etiquetado como `qwen3_moe`, cabría esperar generación de texto y razonamiento, pero no está confirmado por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la etiqueta `multilingual` está presente, pero no se enumeran idiomas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Auditoría de entrenamiento: el repositorio incluye checkpoints intermedios y estados de optimizador, lo que permite reproducir curvas de pérdida y analizar la evolución del ajuste fino sobre el modelo base.
- Reproducción de experimentos: útil para investigadores que quieran replicar el pipeline de full fine-tuning sobre Marco-Nano-Base con el mismo dataset de 50 000 ejemplos (presuntamente amárico).
- Estudio de adaptación multilingüe: si el ajuste se realizó en amárico, sirve para analizar cómo un modelo base multilingüe transfiere capacidades a un idioma de bajos recursos.
- Punto de partida para nuevos ajustes: al contener pesos finales en safetensors, puede servir como inicialización para experimentos posteriores, siempre que se resuelva la licencia.
- Comparación de estrategias de fine-tuning: el estado del trainer permite contrastar full fine-tuning frente a LoRA u otras técnicas sobre el mismo base.
- Docencia y formación: como ejemplo práctico de estructura de repositorio de entrenamiento con manifiesto de carga (UPLOAD_MANIFEST.json) y metadatos originales preservados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (32,6 GB) incluye pesos, checkpoints y estados de optimizador, por lo que no es un indicador fiable del tamaño del modelo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el número de parámetros.
- Opciones de despliegue: los pesos están en safetensors; podría intentarse carga con vLLM o TGI si la arquitectura `qwen3_moe` se confirma, pero no hay garantía ni documentación. No se distribuyen ficheros GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La falta de datos sobre parámetros, contexto, licencia y evaluación impide establecer una comparación rigurosa con alternativas de la familia Qwen3 MoE u otros modelos multilingües.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar el modelo base antes de cualquier despliegue en producción.
- Sin model card técnica: no hay información sobre arquitectura, datos de entrenamiento, evaluación ni sesgos.
- Riesgo de alucinación: desconocido, al no existir evaluación publicada.
- Idiomas: la etiqueta `multilingual` no especifica cobertura real; el ajuste en amárico podría degradar el rendimiento en otros idiomas (olvido catastrófico), algo no verificado.
- Repositorio de investigación: cero descargas y cero likes; no hay evidencia de uso comunitario ni validación externa.
- Checkpoints no reanudables: el autor advierte que los directorios sin pesos no deben tratarse como reanudables.
- Rutas de servidor en configs de adaptadores: pueden romper la carga automática; hay que apuntar explícitamente al repositorio Base público.
- Tamaño del repo (32,6 GB) no equivale al tamaño del modelo: no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-amh-50k-full-ft
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio histórico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
