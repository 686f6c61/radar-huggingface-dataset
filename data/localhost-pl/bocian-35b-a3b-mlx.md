# localhost-pl/Bocian-35B-A3B-MLX

## Resumen

Bocian-35B-A3B-MLX es la distribucion en formato MLX del modelo Bocian S 1.02, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por localhost-pl y orientado a polaco e ingles. Su proposito es ofrecer inferencia en Macs con Apple Silicon sin necesidad de GPU dedicada, manteniendo exactamente los mismos pesos que la version principal del modelo publicada para servidores NVIDIA Blackwell.

La relevancia practica de esta build reside en las optimizaciones de memoria: los pesos ocupan unos 15,9 GB en memoria de GPU y las estructuras auxiliares (tabla de n-gramos PLE de 20,5 GB y embeddings de 1 GB) se leen directamente de disco mediante memmap, lo que permite ejecutar el modelo en equipos de 24 GB. En el repositorio se incluye codigo Python (`bocian.py`) que debe cargarse con `trust_remote_code` para aplicar dichas optimizaciones.

La arquitectura es `qwen4_exp`, con capas densas cuantizadas en NVFP4 y expertos MoE en 3 bits con imatrix; la ventana de contexto, el numero de parametros y los datos de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` (transformer MoE; capas densas NVFP4 y expertos MoE en 3 bits) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en capas densas (copiados bit a bit del modelo entrenado); expertos MoE en 3 bits affine con grupos de 64 y cuantizacion con imatrix; opcionalmente `bocian_act_clamp` |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (`safetensors`), con codigo Python auxiliar (`bocian.py`) |
| Repositorio | 37,4 GB |
| Memoria de GPU en inferencia | 15,9 GB (mas ~1 GB adicional durante la ejecucion) |
| Tamano en disco | Tabla de n-gramos PLE: 20,5 GB; embeddings de tokens: 1 GB (ambos leidos con memmap) |
| Renderizado de puntos | Perplexity en texto polaco: 7,16 |
| Libreria | mlx, mlx-lm |
| Requisitos recomendados | Mac con Apple Silicon y 24 GB de memoria o mas |

## Arquitectura y entrenamiento

El modelo pertenece a la arquitectura `qwen4_exp`, una variante MoE de transformer, aunque los detalles concretos de capas, dimensiones y numero de expertos no estan disponibles en la informacion proporcionada. La build MLX aplica un esquema de cuantizacion mixta: las capas densas se copian sin perdida desde el modelo entrenado en formato NVFP4 (bit a bit) y los expertos MoE se cuantizan a 3 bits con cuantizacion affine por grupos de 64, usando imatrix para elegir el rango y la escala de cada grupo minimizando el error ponderado por la importancia de las entradas.

La version 1.02 elimina la necesidad de recortar las activaciones al rango de entrenamiento NVFP4, porque los canales de expertos que lo excedian fueron reescalados; aun asi, existe la opcion `"bocian_act_clamp": true` en `config.json`, con resultados equivalentes (perplexity 7,156 frente a 7,164). No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. El modelo soporta un modo de razonamiento controlado por `reasoning_effort` (`off`, `low`, `high`, `xhigh`), cuyo rastro se devuelve en el campo `reasoning`.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Modo de razonamiento configurable (`reasoning_effort` con valores `off`, `low`, `high`, `xhigh`), con rastro de pensamiento devuelto en el campo `reasoning`.
- Soporte de llamadas a herramientas (tool calling) en streaming y tambien en modo de razonamiento (pruebas `tool_think` con niveles low/high/xhigh).
- Conversaciones multiturno y razonamiento de varios pasos con agentes.
- Servidor compatible con la API de OpenAI a traves de `mlx_lm.server`.
- Fragmentacion de prompts largos en bloques de 512 tokens para no exceder la memoria de GPU.
- Capacidad de ejecucion en memoria reducida: los embeddings y la tabla PLE de n-gramos se leen de disco con memmap.
- Benchmarking propio del autor: 171/180 en la prueba "bigtest" de 6 categorias en polaco sin razonamiento, 259/400 en LLMzSzŁ, 59/60 en tareas agenticas.

## Casos de uso

- Asistencia conversacional en polaco en aplicaciones locales: el modelo maneja conversaciones multiturno y ofrece calidad medida con perplexity 7,16 en texto polaco, por lo que es adecuado para asistentes que deban funcionar sin conexion en un Mac.
- Generacion de correos y comunicaciones corporativas: con el prompt de ejemplo incluido en la model card (recordatorio de factura vencida) y con `reasoning_effort: off` se obtiene respuesta rapida; para comunicaciones mas complejas se puede activar `low` o `high`.
- Agentes con herramientas en local: la build supera 36/36 pruebas de tool calling en modo de razonamiento y 59/60 en tareas agenticas, lo que la hace util para automatizaciones que encadenen llamadas a APIs.
- Despliegue de un endpoint compatible con OpenAI en una red local: `mlx_lm.server` expone `/v1/chat/completions`, permitiendo integrar el modelo en herramientas existentes que ya hablan el protocolo de OpenAI.
- Prototipado de aplicaciones en Apple Silicon sin depender de infraestructura en la nube: reduce el coste de iteracion y evita enviar datos a terceros.
- Evaluacion de un modelo polaco abierto en investigación: se puede usar como referencia para experimentos de prompting, razonamiento y agentes, con los resultados publicados por el autor como punto de partida.
- Generacion de codigo en polaco o ingles: la prueba bigtest muestra 144/144 en categorias distintas a la de repeticion de lineas de codigo, aunque el modelo puede repetir lineas en ese dominio, por lo que conviene revisar la salida.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Bigtest (180 preguntas, 6 categorias, 3 semillas, sin razonamiento) | 171/180; categorias no codigo: 144/144; 9 fallos son lineas de codigo repetidas |
| Conversaciones multiturno (10 x 3 turnos) | 10/10 |
| Tool calling en streaming | 10/10 |
| `think_gate` (razonamiento low/high, 2 conjuntos de muestreo) | 48/48 |
| `tool_think` (herramientas en razonamiento low/high/xhigh) | 36/36 |
| LLMzSzŁ (400 preguntas, sin razonamiento) | 259/400 |
| Agent60 (tareas agenticas con herramientas) | 59/60 |
| Perplexity en texto polaco (24 x 512) | 7,16 (GGUF IQ3_S: 7,23) |
| Velocidad en M4 Pro 24 GB | ~49 tok/s de generacion, ~540 tok/s de carga de prompt |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria de GPU estimada: 15,9 GB en pesos, con ~1 GB adicional durante la ejecucion; no es posible liberar pesos de MLX a disco.
- Mac recomendado: Apple Silicon con 24 GB de memoria o mas; la version GGUF tiene los mismos requisitos.
- Los Mac de 16 GB no estan soportados actualmente; el autor menciona un variante mas pequeno en plan.
- Rendimiento medido en M4 Pro de 24 GB: aproximadamente 49 tok/s de generacion y 540 tok/s de carga de prompt.
- Para LM Studio en Mac se recomienda la build GGUF, que alcanza ~60 tok/s con MTP, porque LM Studio no ejecuta el codigo incluido en el modelo.
- Despliegue: `mlx_lm.server` (servidor API compatible con OpenAI) y `mlx_lm.chat` (consola) con `--trust-remote-code`.
- Instalacion recomendada: `mlx==0.33.0` y `mlx-lm` desde la rama `main` (la arquitectura `qwen4_exp` aun puede no estar en la version publicada en PyPI).
- Riesgo de `Insufficient Memory` si otras aplicaciones consumen mucha memoria, porque MLX no puede paginar los pesos a disco.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria o tamano con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Idiomas: oficialmente solo polaco e ingles; no hay datos de cobertura para castellano u otras lenguas.
- Riesgo de repeticion: la prueba bigtest muestra 9 fallos por lineas de codigo repetidas, lo que indica posible degeneracion en generacion de codigo.
- Longitud de contexto no disponible: los prompts largos se fragmentan de 512 en 512 tokens, pero no se especifica el limite efectivo de contexto.
- Requisito de 24 GB de memoria: no funciona en Macs de 16 GB, y en Macs de 24 GB compite con el resto de aplicaciones.
- Dependencia de codigo remoto: requiere `trust_remote_code` y la version de `mlx-lm` de la rama `main`; no es cargable en LM Studio.
- Incompatibilidad con LM Studio en su version MLX.
- Licencia Apache-2.0: permisiva para uso comercial, pero el autor remite a la pagina principal del modelo para los limites y advertencias completos.
- No consta informacion sobre sesgos, ni sobre si el modelo fue alineado mediante RLHF o DPO.
- El recuento de parametros no esta verificado; el nombre "35B-A3B" sugiere un modelo MoE grande con activaciones reducidas, pero no hay datos confirmados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/localhost-pl/Bocian-35B-A3B-MLX
- Modelo base y pagina principal: https://huggingface.co/localhost-pl/Bocian-35B-A3B
- Build GGUF: https://huggingface.co/localhost-pl/Bocian-35B-A3B-GGUF
- Build Basalt: https://huggingface.co/localhost-pl/Bocian-35B-A3B-Basalt
- Biblioteca MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
