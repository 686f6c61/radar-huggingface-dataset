# APLUX-Pandora/LFM3-1.7B

## Resumen

LFM3-1.7B de APLUX-Pandora es un paquete de pesos cifrados en formato `.pnpu` para ejecutar el modelo LFM3-1.7B de LiquidAI sobre aceleradores NPU de Qualcomm (familia QCS) mediante el runtime PNPU y el sistema Aidlux LMS. No es un modelo entrenado desde cero: se trata de un fine-tune o empaquetado derivado de `LiquidAI/LFM3-1.7B`, orientado a inferencia en dispositivos embebidos.

El problema que resuelve es la falta de soporte de nivel de produccion para modelos de lenguaje de 1.700 millones de parametros en SoC Qualcomm sin GPU dedicada: el proyecto distribuye variantes cuantizadas Q4_K_M y Q4_0 en un unico fichero cifrado valido para QCS8550, QCS9075, QCS8625 y QCS8275, con SDK de Python (`pandora_lfm3_1p7b`) y demo web.

Es relevante ahora porque cubre un nicho concreto de IA en el borde: modelos de 1,7B con ventana de contexto de 8192 tokens, modo de razonamiento opcional (etiquetas think) y licencia LFM Open License v1.0 con umbral comercial de 10 millones de dolares de ingresos anuales. El repositorio ocupa 25,9 GB, aunque los artefactos de inferencia pesan alrededor de 1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 1,7 mil millones (según denominacion del modelo) |
| Parametros activos | no es MoE (no disponible) |
| Longitud de contexto | 8192 tokens (valor configurado en el ejemplo de la API de Python) |
| Tipos de cuantizacion | Q4_K_M (recomendada, ~1,03 GiB) y Q4_0 (~0,98 GiB) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0), con umbral comercial de 10 millones de USD de ingresos anuales; acuerdo adicional Pandora para contribuciones de APLUX |
| Formato de pesos | `.pnpu` cifrado (paquete propietario para NPU Qualcomm); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `LiquidAI/LFM3-1.7B` (tipo de transformer, atencion linear, hibrido SSM u otra variante) ni los datos de entrenamiento empleados por LiquidAI. Tampoco se especifican tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO.

Lo que si documenta la model card es el proceso de empaquetado de APLUX-Pandora: los pesos originales, tokenizador y ficheros de configuracion se convierten en paquetes `.pnpu` cifrados que se cargan con un SDK especifico (`pandora_lfm3_1p7b`) sobre el runtime PNPU de Aidlux. El SDK expone un modo `thinking` booleano que habilita razonamiento (utilizando etiquetas think) y devuelve el resultado en `result.thinking`. La generacion emplea parametros de muestreo estandar (`do_sample`, `temperature`, `top_k`, `repetition_penalty`) y limita la salida con `max_new_tokens`.

## Capacidades

- Generacion de texto en formato conversacional multi-turno (lista de mensajes con `role` y `content`).
- Modo de razonamiento opcional mediante `thinking=True`, con acceso separado al contenido de razonamiento (`result.thinking`).
- Control fino de decodificacion: `temperature`, `top_k`, `repetition_penalty`, `max_new_tokens`.
- Contexto de 8192 tokens, suficiente para conversaciones extensas o documentos cortos.
- Informacion del estado de finalizacion mediante `result.finish_reason`.
- Ejecucion sobre NPU de Qualcomm sin runtime adicional, siempre que `lms check` devuelva true.
- Soporte multilingue: no disponible.
- Tool calling, function calling, agentes y vision: no documentados en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos industriales o embebidos: el modelo se ejecuta en SoC Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275) con unos 1 GB de paquete cuantizado, lo que permite asistencia por voz o texto en terminales sin GPU.
- Atencion al cliente en kioscos o TPV: la ventana de 8192 tokens y el formato de mensajes permiten gestionar conversaciones multi-turno con historial moderado, manteniendo los datos en el propio dispositivo.
- Resumen y respuesta sobre documentos cortos en el borde: con 8192 tokens de contexto se pueden procesar informes, manuales o registros de unos pocos miles de palabras sin salir del dispositivo.
- Modo de razonamiento para tareas de clasificacion o diagnostico sencillo: activando `thinking=True` el SDK separa la traza de razonamiento de la respuesta final, util para auditar decisiones en entornos donde se requiere trazabilidad.
- Prototipado rapido en Python sobre hardware Qualcomm: el SDK `pandora_lfm3_1p7b` y la demo web facilitan integrar el modelo en scripts o interfaces sin gestionar manualmente el runtime PNPU.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse localmente sobre NPU, el paquete Q4_0 (~0,98 GiB) encaja en dispositivos con almacenamiento y memoria limitados para funciones de generacion de texto sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el modelo corre en NPU. El paquete Q4_K_M ocupa aproximadamente 1,03 GiB y el Q4_0 unos 0,98 GiB en almacenamiento.
- SoC soportados: QCS8550, QCS9075, QCS8625 y QCS8275. QCS6490 no esta soportado.
- GPU recomendadas: no aplica; la ejecucion es sobre NPU Qualcomm mediante el runtime PNPU.
- Cabe en GPU de consumo: no, porque no se distribuyen pesos en formatos estandar (GGUF, safetensors) que puedan cargarse en llama.cpp o vLLM.
- Opciones de despliegue: SDK de Python `pandora_lfm3_1p7b` y demo web del repositorio GitHub del proyecto, sobre Aidlux LMS (requiere `lms check` verdadero). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que Q4_0 es "mas rapido y mas pequeno" que Q4_K_M, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/LFM3-1.7B | 1,7B | 8192 tokens | `.pnpu` cifrado (Q4_K_M, Q4_0) | LFM Open License v1.0 + acuerdo Pandora | Hugging Face (posible acceso privado), demo en GitHub |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7B | no disponible en esta ficha | formatos propios de LiquidAI | LFM Open License v1.0 | Hugging Face |
| Otros modelos de 1,7B en el borde (p. ej. familias Qwen o Llama de tamano similar) | ~1,5-2B | variable segun modelo | GGUF, safetensors | variable | Hugging Face, Ollama, llama.cpp |

La comparativa con modelos de la misma categoria queda limitada porque la informacion proporcionada no incluye datos de rendimiento, contexto del modelo base ni variantes alternativas para NPU Qualcomm.

## Limitaciones y advertencias

- El modelo no se distribuye en formato estandar: los pesos safetensors/GGUF no estan disponibles, solo paquetes `.pnpu` cifrados que requieren el SDK de APLUX y el runtime Aidlux LMS.
- El repositorio pesa 25,9 GB, frente a alrededor de 1 GB del artefacto de inferencia recomendado; conviene descargar solo los ficheros concretos con `--include`.
- La licencia LFM Open License v1.0 excluye el uso comercial a entidades con ingresos anuales de 10 millones de dolares o mas. Ademas, el acuerdo Pandora aplica unicamente a las contribuciones que APLUX puede licenciar.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de calidad.
- El soporte hardware es limitado a los SoC indicados; QCS6490 no esta soportado.
- El modelo es un derivado de 1,7B cuantizado a 4 bits, por lo que la calidad de generacion y razonamiento cabe esperar inferior a la de modelos mayores, aunque no hay cifras publicadas que lo cuantifiquen.
- No se documenta soporte de tool calling, agentes ni multimodalidad; si se necesita, debe verificarse fuera de esta ficha.
- La model card indica que la grabacion de la demo queda reservada para una grabacion posterior a la publicacion, por lo que no hay evidencia publica de rendimiento en video.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Demo en GitHub: https://github.com/APLUX-Pandora/lfm3-1.7b-demo
- Guia de instalacion: https://github.com/APLUX-Pandora/lfm3-1.7b-demo#1-install
- Ejecucion de la demo web: https://github.com/APLUX-Pandora/lfm3-1.7b-demo#3-run-the-web-demo
- API de Python: https://github.com/APLUX-Pandora/lfm3-1.7b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/lfm3-1.7b-demo/blob/main/examples/README.md
- Licencia LFM Open License v1.0: https://huggingface.co/APLUX-Pandora/LFM3-1.7B/blob/main/LICENSES/LFM-Open-License-v1.0.txt
- Acuerdo Pandora: https://huggingface.co/APLUX-Pandora/LFM3-1.7B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
