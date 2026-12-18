# loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom

## Resumen

`loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `mradermacher/Qwen3-VL-8B-Instruct-abliterated-GGUF`, en su variante `Q4_K_M`. No es un modelo nuevo: es una reempaquetadura del Qwen3-VL-8B-Instruct en su version "abliterated" (un fine-tune que elimina la capa de rechazo del modelo original) para ejecutarse sobre el runtime Loom de AMD, orientado a GPU Strix Halo con ROCm.

El modelo subyacente es un Qwen3-VL de 8.000 millones de parametros con capacidad multimodal de entrada de imagen, aunque la implementacion Loom de este paquete **no soporta entrada de imagen**: solo expone el flujo de texto a traves de una API compatible con OpenAI (`/v1/chat/completions`). El paquete esta pensado para inferencia local en hardware AMD Strix Halo, con un contexto de 40.960 tokens por peticion y una sola peticion concurrente.

Su relevancia es acotada pero concreta: es un ejemplo de empaquetado de modelos GGUF para el ecosistema Loom/ROCm, con mediciones publicadas de rendimiento frente a llama.cpp ROCm en el mismo hardware. La publicacion es un "draft runtime": requiere una build concreta de `loom-serve` para funcionar, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-VL-8B-Instruct, base del checkpoint); detalles internos no disponibles |
| Parametros totales | 8.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) generado desde GGUF Q4_K_M |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base: la model card solo describe el empaquetado. Por el nombre del checkpoint se trata de Qwen3-VL-8B-Instruct, un transformer denso de 8.000 millones de parametros de la familia Qwen3-VL, con capacidad de vision en su version original. La variante "abliterated" procede de `mradermacher`, que aplica tecnicas de abliteracion (supresion de direcciones de rechazo en los pesos) sobre el modelo instruct original; no se detallan en la informacion disponible ni el dataset ni el metodo exacto.

La innovacion tecnica de este paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` y una tarjeta `model.json` a partir del GGUF sin modificar, para ejecutarse sobre `loom-serve` (ROCm/hrx-system). El paquete se publica como "draft runtime" generado con `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e` con backports propios, y requiere compilar `loom-serve` desde ese mismo commit. No hay cabezal MTP ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: no aplica segun la model card.
- Entrada de imagen: **no soportada por Loom**, aunque el modelo original Qwen3-VL si la tiene.
- Entrada/salida de audio: no determinado.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de texto en GPU AMD Strix Halo: el paquete esta medido y ajustado para runners DevLab Dispatch con Strix Halo a 85 W, con decodificacion de 43,0 tok/s en prompt corto. Es el escenario principal y el unico validado por el autor.
- Asistentes conversacionales de texto con contexto medio: con 40.960 tokens de ventana se pueden mantener conversaciones multi-turno o procesar documentos de hasta ~32k tokens, aunque el prefill a esa longitud cae a 28,3 tok/s.
- Procesamiento de documentos largos en local: prompts de 1k a 8k tokens con prefill de 592,7 a 118,0 tok/s; util para resumen o extraccion sobre textos de varios miles de palabras en un equipo de escritorio con GPU integrada.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye mediciones comparativas frente a llama.cpp ROCm `b1411` en el mismo GGUF y hardware, por lo que sirve para decidir entre ambos motores en Strix Halo.
- Despliegue via Lemonade: `lemonade pull` permite integrar el modelo en el flujo de Lemonade, aunque la model card advierte que la version publicada de Lemonade todavia no puede servir estos programas.
- Investigacion sobre modelos "abliterated": al eliminar la capa de rechazo, el modelo puede usarse en estudios de sesgo, seguridad o comportamiento de modelos sin alineacion de rechazo, siempre con las cautelas de la seccion de limitaciones.
- Prototipado de servidores compatibles con OpenAI en entornos ROCm: la API `/v1/chat/completions` permite sustituir un endpoint remoto por uno local en pipelines de prueba.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para AMD Strix Halo (runner DevLab Dispatch X2-LA03-S04-D08, limite de 85 W), comparando Loom con llama.cpp ROCm `b1411` sobre el mismo GGUF Q4_K_M:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 43,0 | +1 % |
| Decode tok/s, contexto 2k | 40,3 | +2 % |
| Decode tok/s, contexto 32k | 21,4 | -5 % |
| Prefill tok/s, documento 1k | 592,7 | -50 % |
| Prefill tok/s, documento 2k | 377,8 | -69 % |
| Prefill tok/s, documento 8k | 118,0 | -89 % |
| Prefill tok/s, documento 16k | 57,7 | -94 % |
| Prefill tok/s, documento 32k | 28,3 | -96 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones, sin ajuste fino en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, sin drafting en ninguno. Un margen dentro de +-3 % se considera empate. Loom iguala o supera ligeramente a llama.cpp en decodificacion, pero su prefill es entre 2 y 25 veces mas lento segun la longitud del documento. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 8B, lo que tipicamente ocupa en torno a 5-6 GB de pesos, pero la model card no lo confirma.
- GPU objetivo: AMD Strix Halo (ROCm), con mediciones en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU NVIDIA o consumer de escritorio: no disponible; el paquete esta generado para el runtime Loom sobre AMD.
- Despliegue: `lemonade pull loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom`, o bien `loom-fetch` + `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
- Advertencia de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Latencia y throughput: 43,0 tok/s de decode en prompt corto y 592,7 tok/s de prefill en documento de 1k tokens en Strix Halo; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-VL-8B-Instruct-abliterated Q4_K_M para Loom) | 8B | 40.960 tokens | 43,0 tok/s decode en Strix Halo; prefill 592,7 tok/s a 1k | MIT | Paquete Loom; requiere build especifica de `loom-serve` |
| `mradermacher/Qwen3-VL-8B-Instruct-abliterated-GGUF` | 8B | no disponible | no disponible | MIT (segun este paquete) | GGUF estandar; ejecutable con llama.cpp |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 8B | 65.536 tokens (configurado) | Decode similar (+-2 %); prefill hasta 25x mas rapido | MIT (herramienta) | Ampliamente disponible |
| Qwen3-VL-8B-Instruct original | 8B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Entrada de imagen no soportada**: aunque el modelo base Qwen3-VL es multimodal, Loom no implementa la vision; el paquete solo sirve texto.
- **Estado de borrador**: la model card indica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto. No es un paquete listo para produccion.
- **Sin evidencia de correccion**: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence"; no hay verificacion publicada de que las salidas coincidan token a token con la referencia de llama.cpp.
- **Prefill muy lento**: entre -50 % y -96 % frente a llama.cpp segun la longitud del documento; los casos de uso con documentos largos son poco practicos en Loom.
- **Concurrencia limitada a 1 peticion** y salida maxima de 4.096 tokens.
- **Modelo abliterated**: la supresion de la capa de rechazo aumenta el riesgo de generar contenido danino o inapropiado; requiere filtros y politicas propias en produccion.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de calidad del modelo; el riesgo es el propio de un modelo de 8B sin datos de benchmark.
- **Tool calling no determinado**: no se puede asumir soporte de function calling sin probarlo.
- **Idiomas no documentados**: no hay informacion sobre cobertura multilingue.
- **Licencia MIT**: permite uso comercial, pero el modelo base Qwen3-VL y el fine-tune de mradermacher pueden tener condiciones adicionales no reflejadas en esta ficha.
- **Solo AMD Strix Halo**: no hay evidencia de funcionamiento en otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Qwen3-VL-8B-Instruct-abliterated-GGUF
- Repositorio ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50202869629
