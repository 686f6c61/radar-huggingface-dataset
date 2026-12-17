# lecheyne24/qwen2.5-3b-abliterated

## Resumen

`lecheyne24/qwen2.5-3b-abliterated` es una variante "abliterated" del modelo Qwen2.5-3B-Instruct de Alibaba, publicada por el usuario lecheyne24 en Hugging Face. La tecnica de abliteration consiste en eliminar o atenuar la direccion de rechazo aprendida durante el ajuste por instrucciones, de modo que el modelo deja de negarse a responder ciertas peticiones. En este caso, la model card indica una "biprojection" de rango 1 que preserva la norma sobre las proyecciones `o_proj` y `down_proj` de todas las capas, con un factor alpha de 1,15.

El modelo conserva la arquitectura y el tamano del Qwen2.5-3B-Instruct original: 3.085.938.688 parametros, lo que lo situa en la categoria de modelos pequenos aptos para GPU de consumo. El repositorio incluye pesos en safetensors y GGUF, con una cuantizacion Q4_K_M mencionada en la model card, y esta etiquetado como compatible con endpoints y con la libreria llama.cpp.

Su relevancia es limitada pero concreta: sirve como ejemplo de una tecnica de modificacion de pesos aplicada a un modelo instruct pequeno, y resulta util para quienes investigan comportamiento de rechazo, seguridad de modelos o despliegue local con llama.cpp. No obstante, la informacion publicada es muy escasa y no incluye datos de evaluacion, licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (mencionada en la model card); pesos safetensors y GGUF en el repo |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.085.938.688 parametros. Sobre ese checkpoint se aplica una modificacion de pesos descrita en la model card como "refusal-direction rank-1 norm-preserving biprojection on o_proj+down_proj, all layers, alpha 1.15". En terminos practicos, se identifica una direccion de rechazo en el espacio de activaciones y se proyecta fuera de las matrices `o_proj` (proyeccion de salida de la atencion) y `down_proj` (proyeccion descendente del MLP) en todas las capas, con un factor de escala de 1,15 y preservando la norma de los pesos.

La model card menciona ademas "posture gauntlet 8/8" y "residual hedge 0", que parecen referirse a una bateria interna de pruebas de comportamiento superada (8 de 8) y a un ajuste residual nulo, aunque no se detalla la metodologia. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales; el ajuste por instrucciones procede del modelo base Qwen2.5-3B-Instruct.

## Capacidades

- Generacion de texto conversacional en el formato instruct heredado de Qwen2.5-3B-Instruct.
- Razonamiento y resolucion de tareas de dificultad media, limitado por el tamano de 3B parametros.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-Instruct (no verificado en esta variante).
- Capacidad multilingue heredada del modelo base (Qwen2.5 soporta varios idiomas), aunque no se declara lista de idiomas en el repo.
- Comportamiento de rechazo atenuado o eliminado en las direcciones modificadas, que es el objetivo declarado de la abliteration.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre seguridad y comportamiento de rechazo: el modelo permite estudiar como la proyeccion de una direccion de rechazo afecta a las respuestas en un transformer pequeno, comparando con el Qwen2.5-3B-Instruct original.
- Despliegue local en equipos con GPU de consumo: con 3B parametros y cuantizacion Q4_K_M, cabe en GPUs de 8 GB o menos y se puede ejecutar con llama.cpp u Ollama para prototipos conversacionales.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio reproducible de la "biprojection" de rango 1 descrita en la model card, para comparar con otras implementaciones.
- Generacion de texto en entornos sin restricciones de contenido: util en tareas creativas o de redaccion donde el modelo base tiende a rechazar peticiones, siempre que el usuario asuma la responsabilidad legal y etica.
- Fine-tuning posterior: al estar en safetensors, puede servir como punto de partida para ajustes especificos en dominios donde se quiera un comportamiento menos restrictivo.
- Integracion en pipelines de CI/CD para pruebas de regresion de comportamiento: permite verificar que las respuestas del modelo no incluyen rechazos no deseados en un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q4_K_M (3,08B parametros a ~4 bits), unos 6-7 GB en fp16.
- GPU recomendadas: cualquier GPU con 8 GB o mas para cuantizacion Q4_K_M (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o superiores con cuantizacion; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp (libreria declarada en el repo), Ollama, vLLM, TGI y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lecheyne24/qwen2.5-3b-abliterated | 3,08B | no disponible | no disponible | Hugging Face (824 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3,08B | no disponible en esta ficha | Qwen license (segun el modelo base) | Hugging Face |
| Llama-3.2-3B-Instruct | 3,2B | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Gemma-2-2B-it | 2,6B | no disponible en esta ficha | Gemma Terms of Use | Hugging Face |

La comparativa se limita a parametros y disponibilidad porque no hay datos de rendimiento publicados para esta variante. Frente al Qwen2.5-3B-Instruct original, la diferencia principal es la modificacion de pesos para atenuar el rechazo, no la arquitectura ni el tamano.

## Limitaciones y advertencias

- La abliteration puede degradar la calidad general de las respuestas y aumentar la probabilidad de contenido inapropiado o incorrecto; no hay evaluaciones publicadas que cuantifiquen este efecto.
- Riesgo de alucinacion presente, como en cualquier modelo de 3B parametros, y potencialmente mayor tras la modificacion de pesos.
- No se declara licencia en el repositorio, lo que impide determinar si el uso comercial esta permitido; el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que puede aplicar.
- No se declaran idiomas soportados ni longitud de contexto en la informacion del repo; habria que consultar el modelo base para esos datos.
- La model card es muy breve y no documenta el proceso de evaluacion ("posture gauntlet 8/8") ni los posibles efectos secundarios de la biproyeccion.
- El modelo esta disenado para reducir rechazos, lo que puede entrar en conflicto con politicas de uso responsable y con requisitos regulatorios en produccion.
- El numero de descargas (824) y likes (0) es bajo, por lo que no hay evidencia comunitaria de estabilidad o calidad.

## Enlaces

- Hugging Face: https://huggingface.co/lecheyne24/qwen2.5-3b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
