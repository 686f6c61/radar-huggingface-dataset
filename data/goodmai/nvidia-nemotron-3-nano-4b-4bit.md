# goodmai/NVIDIA-Nemotron-3-Nano-4B-4bit

## Resumen

NVIDIA-Nemotron-3-Nano-4B-4bit es una cuantizacion en 4 bits del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por el usuario goodmai. Se trata de una conversion al formato MLX, realizada con mlx-lm 0.31.2 a partir del checkpoint original en BF16 de NVIDIA, pensada para ejecutar el modelo en Apple Silicon de forma nativa sin Python en el caso de la aplicacion Basalt que lo distribuye.

El modelo base es un transformer de la familia Nemotron 3 en su variante Nano, con aproximadamente 3.970 millones de parametros (3,97 B segun los pesos en safetensors). Su proposito es la generacion de texto conversacional, con un enfasis claro en instrucciones, uso de herramientas y razonamiento agentico, a juzgar por la composicion de los datasets de post-entrenamiento declarados (agentic, tool use, calendar scheduling, structured outputs, math proofs, competitive programming).

La relevancia de esta ficha concreta es practica: ofrece una via para ejecutar un modelo de NVIDIA con pipeline de post-entrenamiento orientado a agentes en equipos de consumo Apple, con un repo de solo 2,3 GB. La informacion publica disponible es escasa en cuanto a arquitectura detallada, contexto y benchmarks, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer de la familia Nemotron 3 (tag `nemotron_h`), pesos en MLX |
| Parametros totales | 3.973.556.832 (3,97 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta publicacion); el base existe en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors en formato MLX (libreria mlx, custom_code) |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Tamano del repositorio | 2,3 GB |
| Herramienta de conversion | mlx-lm 0.31.2 |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura interna del modelo base; unicamente indica que se trata de una conversion a MLX desde el checkpoint BF16 de NVIDIA y que el tag de arquitectura es `nemotron_h`. No se detallan numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion cuantitativa del dataset.

Lo que si se puede inferir con rigor son los datasets de entrenamiento y post-entrenamiento declarados en los metadatos: Nemotron-CC-v2 (corpus general), Nemotron-Post-Training-Dataset-v2, Nemotron-Science-v1, Nemotron-Instruction-Following-Chat-v1, Nemotron-Agentic-v1, Nemotron-Competitive-Programming-v1, Nemotron-Math-Proofs-v1, ademas de varios conjuntos de refuerzo (RL) centrados en uso de herramientas conversacionales, seguimiento de instrucciones, planificacion de calendario y salidas estructuradas. Esta combinacion sugiere un pipeline de post-entrenamiento con RLHF o RL especifico para agentes e instrucciones, aunque los detalles tecnicos del mismo no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de instrucciones, reforzado mediante datasets dedicados de instruction following y structured outputs.
- Uso de herramientas y function calling, segun los datasets de RL de tool use y agentic conversational.
- Razonamiento agentico y planificacion multi-paso, con entrenamiento especifico en scheduling de calendario.
- Razonamiento matematico y demostraciones, a partir de Nemotron-Math-Proofs-v1.
- Generacion de codigo, con entrenamiento en programacion competitiva (Nemotron-Competitive-Programming-v1).
- Salidas estructuradas (JSON y formatos restringidos), por el dataset de RL de structured outputs.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Asistente conversacional local en macOS: al estar en formato MLX y pesar 2,3 GB, se puede cargar con mlx-lm en un Mac con Apple Silicon y mantener conversaciones multi-turno sin conexion, lo que resulta adecuado para prototipado y uso personal.
- Agente de planificacion de agenda: el entrenamiento especifico en calendar scheduling y tool use permite integrarlo en flujos que consulten APIs de calendario y generen eventos estructurados.
- Automatizacion de soporte con function calling: el modelo puede emitir llamadas a herramientas en formato estructurado, lo que facilita conectarlo a backends de ticketing o CRM mediante un orquestador.
- Generacion de codigo asistida en local: con entrenamiento en programacion competitiva, sirve para autocompletar funciones y resolver problemas algoritmicos en un entorno de desarrollo sin GPU dedicada.
- Extraccion de datos estructurados: el entrenamiento en structured outputs lo hace util para transformar texto libre en JSON validable en pipelines de ingestion.
- Razonamiento matematico y verificacion de demostraciones: adecuado para tareas educativas o de comprobacion de pasos intermedios en entornos donde no se quiera enviar datos a la nube.
- Prototipado de agentes multi-paso: su tamano reducido permite iterar rapidamente sobre disenos de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado en 4 bits y pesar 2,3 GB en el repositorio, la inferencia requiere aproximadamente 3-4 GB de memoria unificada o VRAM, incluyendo overhead de runtime.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4); no es directamente compatible con CUDA sin reconvertir el modelo.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada; en el ecosistema NVIDIA habria que usar el checkpoint BF16 original o una cuantizacion GGUF equivalente.
- Opciones de despliegue: mlx-lm (libreria nativa), la aplicacion Basalt v0.11.0 para macOS, y servidores REST via `basalt serve --rest`. Para CUDA seria necesario usar el modelo base en otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-4bit (esta ficha) | 3,97 B | no disponible | MLX safetensors 4-bit | nvidia-nemotron-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 3,97 B | no disponible | safetensors BF16 | nvidia-nemotron-open-model-license | Hugging Face |
| mlx-community/NVIDIA-Nemotron-3-Nano-4B-4bit | 3,97 B | no disponible | MLX safetensors 4-bit | nvidia-nemotron-open-model-license | Hugging Face |

Las tres entradas corresponden al mismo modelo base en distintos formatos o autores de conversion; no se dispone de datos de benchmarks para comparar rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a modelos de 4 B de parametros, especialmente en tareas de conocimiento factual extenso.
- La licencia nvidia-nemotron-open-model-license no es una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- La cuantizacion en 4 bits puede degradar la calidad respecto al checkpoint BF16 original, en especial en tareas de razonamiento matematico y salidas estructuradas estrictas.
- El formato MLX limita el despliegue a Apple Silicon; para produccion en servidores con GPU NVIDIA hay que usar el modelo base u otra conversion.
- No se especifica la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.
- La publicacion la mantiene un usuario individual (goodmai) y no NVIDIA directamente, por lo que no hay garantias de soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/NVIDIA-Nemotron-3-Nano-4B-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Conversion upstream en mlx-community: https://huggingface.co/mlx-community/NVIDIA-Nemotron-3-Nano-4B-4bit
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Aplicacion Basalt: https://bas-alt.vercel.app
- Repositorio Basalt (release v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
