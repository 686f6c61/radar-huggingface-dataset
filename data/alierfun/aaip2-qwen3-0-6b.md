# AliErfun/AAIP2-Qwen3-0.6B

## Resumen

AAIP2-Qwen3-0.6B es un derivado del modelo Qwen/Qwen3-0.6B publicado por el usuario AliErfun en Hugging Face. Se distribuye como pesos GGUF cuantizados (Q4_K_M) y un adaptador LoRA de rango 4 denominado "critic", entrenado en CPU. El objetivo declarado es ofrecer un núcleo compacto de despliegue junto con un revisor de evidencia local seleccionable por el host, pensado para entornos con recursos muy limitados.

El modelo hereda la arquitectura y el tokenizador de Qwen3-0.6B (transformer denso de 0,6 mil millones de parámetros) y añade un proceso de ajuste supervisado (SFT) y DPO offline sobre el núcleo, más un adaptador critic entrenado con SFT y DPO. La model card advierte explícitamente de que la calidad semántica, la seguridad y la compatibilidad con ARMv7/32 bits no están certificadas.

Su relevancia es limitada pero concreta: es un ejemplo de pipeline de ajuste y cuantización reproducible en CPU con verificación de checksums, orientado a aplicaciones de chat con recuperación (RAG) donde el host impone las citas y no confía en las llamadas a herramientas generadas por el modelo. El repositorio ocupa 0,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en rango 4 |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | No disponible (se indica que aplica la licencia del modelo base; no se afirma una licencia nueva) |
| Formato de pesos | GGUF (llama-cpp-python); LoRA critic en GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6 B de parámetros con tokenizador multilingüe. Sobre esa base se realizó un ajuste supervisado del núcleo (SFT4487), seguido de DPO offline (DPO3229). El adaptador critic se entrenó por separado con SFT840 y actualizaciones DPO3229, y se distribuye como LoRA de rango 4 (2.309.728 bytes) que se aplica al núcleo, no como modelo autónomo.

El entrenamiento se completó en CPU. La model card indica que la finalización del entrenamiento y los checksums SHA256 están verificados, pero no certifica la calidad semántica, la seguridad ni la compatibilidad con ARMv7/32 bits. No se publican datasets en bruto, contenido de conversaciones privadas, tokens de acceso ni estado del optimizador. El núcleo fusionado se distribuye en Q4_K_M (396.704.608 bytes) junto con ficheros sidecar SHA256 y un manifiesto.

## Capacidades

- Generación de texto en persa e inglés.
- Conversación multi-turno mediante el formato de chat de Qwen3.
- Soporte de tool calling / function calling, aunque la model card advierte de que los modelos pequeños pueden emitir llamadas malformadas.
- Uso como núcleo de chat con recuperación (RAG) cuando el host impone las citas y la evidencia.
- Adaptador critic seleccionable por el host para revisión de evidencia, sin fusión silenciosa en el núcleo.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Chat de bajo consumo en CPU: el núcleo Q4_K_M (unos 397 MB) cabe en memoria RAM convencional y permite servir un asistente conversacional básico en máquinas sin GPU, usando llama-cpp-python.
- RAG con citas controladas por el host: la aplicación recupera fragmentos y los inyecta en el prompt; el modelo redacta la respuesta y el host valida las citas, evitando confiar en llamadas a herramientas generadas por el modelo.
- Revisión de evidencia con el adaptador critic: el host puede invocar el LoRA de rango 4 como revisor separado de los fragmentos recuperados antes de mostrar la respuesta final.
- Prototipado de pipelines de ajuste en CPU: el repositorio documenta SFT, DPO offline, cuantización Q4_K_M y verificación de checksums, útil como plantilla reproducible para experimentos con modelos de 0,6 B.
- Asistente multilingüe persa-inglés de ámbito acotado: para tareas de resumen o reformulación en esos dos idiomas en entornos con restricciones de cómputo.
- Evaluación de robustez de tool calling: al ser un modelo pequeño con llamadas potencialmente malformadas, sirve para probar capas de validación y reintentos en el host antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q4_K_M ocupa 396.704.608 bytes (aproximadamente 397 MB); se necesita además memoria para el contexto y el runtime de llama.cpp.
- GPU recomendadas: no disponible; el entrenamiento se realizó en CPU y el despliegue declarado es llama-cpp-python.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama-cpp-python (librería declarada); otros runtimes GGUF como llama.cpp u Ollama no están confirmados en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AAIP2-Qwen3-0.6B | 0,6 B | No disponible | No disponible (aplica la del base) | GGUF en HF, 0 descargas |
| Qwen/Qwen3-0.6B (base) | 0,6 B | No disponible en esta ficha | Licencia del modelo base | Modelo oficial en HF |
| Otros derivados GGUF de Qwen3-0.6B | 0,6 B | No disponible | Variable segun autor | Amplia disponibilidad en HF |

La comparativa se limita a señalar que AAIP2-Qwen3-0.6B es un derivado cuantizado del modelo oficial Qwen3-0.6B con un adaptador critic adicional; no se dispone de datos de rendimiento para comparar calidad frente al base ni frente a otros derivados.

## Limitaciones y advertencias

- La model card advierte de que los modelos pequeños pueden alucinar y emitir llamadas a herramientas malformadas.
- La calidad semántica y la seguridad no están certificadas por el autor.
- La compatibilidad con ARMv7/32 bits no está certificada.
- La licencia no está declarada de forma explícita; se indica que aplica la del modelo base y que no se ha realizado una auditoría legal exhaustiva de las obligaciones derivadas del entrenamiento.
- El adaptador critic no es autónomo: requiere el núcleo y debe seleccionarse explícitamente en el host.
- El soporte de idiomas se limita a persa e inglés según las etiquetas; no hay evidencia de rendimiento en castellano.
- No se publican datasets de entrenamiento ni estado del optimizador, lo que dificulta la reproducibilidad completa.
- El repositorio no registra descargas ni likes, por lo que no hay validación comunitaria del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AliErfun/AAIP2-Qwen3-0.6B
- Demo de chat: https://huggingface.co/spaces/AliErfun/AAIP2-Chat
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
