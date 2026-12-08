# Aero-Ex/ComfyUI-SkinToken

## Resumen

SkinTokens es un modelo de rigging y skinning automatico para mallas 3D desarrollado originalmente por VAST-AI-Research. Este repositorio concreto, publicado por Aero-Ex, no contiene un modelo nuevo sino una conversion del checkpoint original `grpo_1400.ckpt` (junto con su VAE de skin) a formato de fichero unico compatible con el nodo nativo de ComfyUI del mismo autor. El problema que resuelve es la asignacion automatica de pesos de skin a vertices de un modelo 3D, una tarea tradicionalmente manual y costosa en pipelines de animacion.

La arquitectura combina un codificador de forma geometrica, un modelo de lenguaje basado en Qwen3-0.6B y un decodificador de skin, lo que sugiere un enfoque en el que la topologia y las coordenadas de la malla se serializan como tokens y el LLM predice la particion de pesos por vertice. El checkpoint original fue afinado con GRPO, lo que indica un ajuste por refuerzo sobre la tarea de skinning.

Es relevante para desarrolladores de pipelines 3D porque ofrece dos variantes listas para usar en ComfyUI (bf16 e INT8) con licencia MIT, lo que facilita su integracion en flujos de trabajo de rigging automatizado sin dependencias de servicios externos. El repositorio ocupa 1,8 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de forma + LLM (Qwen3-0.6B) + decodificador de skin, con VAE de skin |
| Parametros totales | no disponible (el LLM base tiene 0,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 e INT8 (lineales del LLM en INT8 con ConvRot, resto bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (LLM base Qwen3-0.6B bajo Apache-2.0) |
| Formato de pesos | safetensors (fichero unico para ComfyUI) |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques encadenados: un codificador que procesa la forma de la malla, un modelo de lenguaje Qwen3-0.6B que opera sobre la representacion tokenizada de la geometria y un decodificador de skin que produce los pesos por vertice. La presencia de un VAE de skin indica que los pesos se codifican en un espacio latente antes de ser decodificados, lo que permite al LLM trabajar sobre una representacion compacta en lugar de sobre la matriz completa de pesos.

El checkpoint incluido, `grpo_1400.ckpt`, fue afinado mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de anotacion de los datos de skinning. Las dos conversiones incluidas en este repositorio se generaron con el script `convert_skintokens.py` del node pack, usando `--int8` para la variante cuantizada.

## Capacidades

- Prediccion de pesos de skin por vertice a partir de la geometria de una malla 3D.
- Rigging automatico: generacion de la particion de influencias necesaria para animar un modelo.
- Integracion nativa en ComfyUI mediante el nodo Load SkinTokens Model y el node pack ComfyUI-SkinTokens.
- Ejecucion local con dos niveles de precision (bf16 e INT8) para adaptarse a distinta VRAM.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling, agentes ni multilingues; el uso esta acotado a la tarea de skinning.

## Casos de uso

- Rigging automatizado de personajes: el modelo asigna pesos de skin a una malla humana o de criatura, reduciendo el trabajo manual de un rigger en la fase de skinning.
- Prototipado rapido en estudios pequenos: con el checkpoint INT8 (0,70 GB) se puede iterar sobre variantes de malla en una GPU de consumo dentro de ComfyUI.
- Pipelines de asset production: integrado como nodo en un grafo de ComfyUI, permite encadenar generacion de malla, skinning y exportacion en un flujo reproducible.
- Conversion de assets heredados: aplicar skinning automatico a mallas antiguas sin pesos o con pesos incompletos antes de reanimarlas.
- Educacion y experimentacion: el formato de fichero unico y la licencia MIT facilitan su uso en cursos y pruebas de investigacion sobre rigging con modelos generativos.
- Investigacion en RL para geometria: al partir de un checkpoint afinado con GRPO, sirve como base para estudiar la aplicacion de aprendizaje por refuerzo a tareas de skinning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint bf16 ocupa 1,09 GB y el INT8 0,70 GB en disco, por lo que la huella en VRAM sera del mismo orden mas el overhead del codificador, VAE y decodificador.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con al menos unos pocos GB de VRAM libre deberia poder cargar la variante INT8.
- Cabe en GPU de consumo: probablemente si, dado el tamano de los ficheros, aunque no se confirma en la documentacion.
- Opciones de despliegue: ComfyUI con el node pack ComfyUI-SkinTokens (unico soportado segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aero-Ex/ComfyUI-SkinToken | no disponible (LLM 0,6B) | no disponible | Skinning 3D | MIT | Hugging Face, ComfyUI |
| VAST-AI/SkinTokens | no disponible (LLM 0,6B) | no disponible | Skinning 3D | MIT | Hugging Face (checkpoint original) |
| Alternativas de skinning automatico | no disponible | no disponible | Skinning 3D | no disponible | no disponible |

La unica comparacion documentada es con el modelo base VAST-AI/SkinTokens, del que este repositorio es una conversion de formato. No se dispone de informacion sobre otros modelos comparables en la misma categoria.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversion del checkpoint `grpo_1400.ckpt` de VAST-AI/SkinTokens; las mejoras o limitaciones son las del modelo original.
- Solo funciona con el node pack ComfyUI-SkinTokens; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- No hay informacion sobre sesgos, tasa de alucinacion ni calidad del skinning en mallas fuera de la distribucion de entrenamiento.
- La variante INT8 puede introducir perdida de precision en los pesos de skin; no se cuantifica en la model card.
- Sin datos de contexto, idiomas ni benchmarks, la evaluacion de calidad debe hacerse empiricamente sobre las mallas objetivo.
- La licencia MIT permite uso comercial, pero el LLM base Qwen3-0.6B esta bajo Apache-2.0, cuyos terminos deben respetarse en la redistribucion.
- El repositorio no registra descargas ni likes, por lo que no hay validacion comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aero-Ex/ComfyUI-SkinToken
- Modelo base: https://huggingface.co/VAST-AI/SkinTokens
- Node pack ComfyUI: https://github.com/Aero-Ex/ComfyUI-SkinTokens
- LLM base: Qwen3-0.6B (Apache-2.0)
