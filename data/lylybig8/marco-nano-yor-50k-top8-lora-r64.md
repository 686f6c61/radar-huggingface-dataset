# lylybig8/Marco-Nano-yor-50k-top8-lora-r64

## Resumen

Marco-Nano-yor-50k-top8-lora-r64 es un checkpoint de ajuste fino (LoRA con rango 64) derivado del modelo base lylybig8/Marco-Nano-Base, publicado por el usuario lylybig8 en Hugging Face. Por el nombre se deduce que se trata de un adaptador LoRA entrenado sobre 50.000 ejemplos (posiblemente del idioma yoruba, por el sufijo "yor") con una configuración top-8, lo que sugiere una arquitectura de mezcla de expertos (MoE) en el modelo base. El repositorio contiene pesos finales, checkpoints intermedios y estados de optimizador, con un tamaño total de 3,7 GB.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación sin documentación técnica publicada, sin licencia declarada, sin resultados de benchmarks y con cero descargas. El autor remite a un índice de repositorio histórico (Multilingual-MoE-historical-files) y conserva metadatos originales en `original_metadata/`. No hay información sobre el número de parámetros, la longitud de contexto ni el proceso de entrenamiento más allá de lo que sugiere el nombre del repositorio.

Por tanto, esta ficha documenta lo que se puede verificar del repositorio y marca explícitamente como "no disponible" todo aquello que la model card no especifica. No debe interpretarse como una evaluación de calidad del modelo, sino como un inventario de los datos públicos existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun tags del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 segun nombre del repositorio, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue (tag); lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | lylybig8/Marco-Nano-Base |
| Tipo de ajuste | LoRA, rango 64 (segun nombre del repositorio) |
| Tamano del repositorio | 3,7 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del adaptador. Los tags indican `mixture-of-experts` y `multilingual`, y el nombre del repositorio incluye "top8" y "lora-r64", lo que sugiere un ajuste LoRA de rango 64 sobre un modelo MoE con enrutamiento top-8. El sufijo "yor-50k" apunta a un conjunto de entrenamiento de 50.000 muestras, presumiblemente en yoruba, aunque no se confirma en la documentación.

El repositorio contiene, segun la propia model card, pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando estaban presentes. Se advierte de que los directorios de checkpoint sin archivos de pesos se conservan tal cual y no deben asumirse reanudables. Los metadatos originales y los atributos Git se preservan byte a byte en `original_metadata/`. No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto multilingüe: el tag `multilingual` sugiere cobertura de varios idiomas, aunque no se especifica cuáles.
- Ajuste específico sobre yoruba (inferido del sufijo "yor"): posible mejora en ese idioma respecto al modelo base, sin datos que lo confirmen.
- Herencia de capacidades del modelo base Marco-Nano-Base: no documentadas en este repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que no hay documentación funcional ni benchmarks, los casos de uso solo pueden plantearse como hipótesis de investigación, no como recomendaciones de producción:

- Investigación sobre ajuste LoRA en modelos MoE multilingües: el repositorio permite estudiar la configuración r64/top8 y comparar checkpoints intermedios, siempre que se cargue explícitamente el modelo base público.
- Experimentación con yoruba y otras lenguas de bajos recursos: si el ajuste "yor-50k" se confirma, podría servir como punto de partida para evaluar la mejora en ese idioma frente al base.
- Reproducción de pipelines de entrenamiento: los estados de optimizador y checkpoints intermedios permiten analizar curvas de entrenamiento, aunque la model card advierte que no todos son reanudables.
- Auditoría de artefactos de investigación: el manifiesto UPLOAD_MANIFEST.json y `original_metadata/` facilitan la trazabilidad de archivos.
- Estudio de preservación de metadatos: útil para quienes investigan reproducibilidad en repositorios de modelos.
- Docencia sobre empaquetado de checkpoints: ejemplo de repositorio que mezcla pesos finales, intermedios y estados de entrenador.

No se recomienda su uso en producción, atención al cliente, generación de código ni pipelines de CI/CD sin una evaluación previa del modelo base y del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (3,7 GB) incluye pesos, checkpoints y estados de optimizador, por lo que no equivale al tamaño de los pesos finales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no documentadas; al ser un adaptador LoRA sobre un base MoE, requeriría cargar el base lylybig8/Marco-Nano-Base y aplicar el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia (Marco-Nano) ni alternativas documentadas con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se autoriza explícitamente ningún uso, incluido el comercial; conviene contactar con el autor antes de cualquier despliegue.
- Sin documentación de arquitectura, contexto ni datos de entrenamiento: imposible evaluar riesgos de sesgo o alucinación con rigor.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Checkpoints intermedios sin garantía de reanudabilidad, según advierte la model card.
- Los adaptadores pueden conservar rutas de servidor originales en sus configuraciones; es necesario cargar explícitamente el repositorio base público correspondiente.
- Posible especialización en yoruba con riesgo de degradación en otros idiomas, no verificable.
- No apto para producción sin evaluación independiente y sin licencia clara.

## Enlaces

- Repositorio del modelo: https://huggingface.co/lylybig8/Marco-Nano-yor-50k-top8-lora-r64
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice del repositorio histórico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
