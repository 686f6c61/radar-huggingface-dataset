# gostar77/qwen4-35b-a3b-hessians

## Resumen

`gostar77/qwen4-35b-a3b-hessians` no es un modelo de lenguaje propiamente dicho, sino un conjunto de matrices de calibración (matrices de Gram, H = XᵀX) para el modelo base Qwen/Qwen4-35B-A3B. El autor, gostar77, las publica como material auxiliar para la cuantización GPTQ: son las estadísticas de activación que permiten calcular los errores de reconstrucción ponderados por Hessiana al comprimir cada capa lineal del modelo.

El repositorio ocupa 17,2 GB y contiene las Gram de todas las capas lineales cuantizables del modelo: las del tronco (atención, SSM y salida) en las 40 capas, las de los expertos enrutados (gate/up y down) y las del experto compartido, además de la entrada del `lm_head`. Las matrices se registraron sobre el modelo en BF16 con el motor radiance, usando TP2 sobre dos R9700, y constituyen la calibración detrás de las cuantizaciones IQ5R e IQ6R publicadas por el mismo autor.

Su relevancia es práctica: cualquiera que quiera reproducir o generar sus propias cuantizaciones GPTQ de Qwen4-35B-A3B puede reutilizar estas Gram con `rad-convert` en lugar de recalcularlas, lo que ahorra el coste de pasar el corpus de calibración por el modelo completo. Es material de infraestructura de cuantización, no un checkpoint listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de calibración (Gram, H = XᵀX) para cuantización GPTQ; modelo base Qwen4-35B-A3B (MoE) |
| Parametros totales | no disponible (el modelo base es Qwen4-35B-A3B; el repo contiene Gram, no pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (corpus de calibración con documentos de hasta 20.796 tokens) |
| Tipos de cuantizacion | Gram para GPTQ; cuantizaciones derivadas IQ5R e IQ6R (formato radiance) |
| Idiomas soportados | no disponible (corpus de calibración con prompts en 65+ idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | RADGRAM2 (cabecera de 32 bytes + K×K f32 little-endian) y safetensors (Gram del tronco empaquetadas en triángulo superior) |

## Arquitectura y entrenamiento

El contenido son matrices de Gram por cada capa lineal cuantizada del modelo base. Para las lineales del tronco (`attn_qg`, `attn_k`, `attn_v`, `attn_output`, `ssm_inz`, `ssm_out`) y para el experto compartido (`ffn_gate_up_shexp`) hay una Gram por capa y rango. Para los expertos enrutados, `ffn_gate_up_exps` usa una única Gram por capa (todos los expertos leen la misma entrada), mientras que `ffn_down_exps` dispone de una Gram agrupada por capa y, además, de una Gram por experto (256 por capa) empaquetada en tar. Se incluyen también la Gram de entrada del `lm_head` (`gram.r0.output.bin` y `output.input.safetensors`).

El corpus de calibración tiene 2.439.853 tokens en 907 documentos de hasta 20.796 tokens. Los prompts provienen de datasets públicos (WildChat-1M, UltraChat-200k, no_robots, OpenCodeReasoning, Magicoder-OSS-Instruct, trayectorias de SWE-agent, hermes-function-calling, func-calling, glaive, OpenR1-Math, OpenThoughts, Aya y Wikipedia en 15 idiomas) y las respuestas las generó el propio Qwen4-35B-A3B a temperatura 0,8 y top-p 0,95, con esfuerzos de razonamiento none, low, high y xhigh. Cada documento se renderiza con la plantilla de chat del modelo, incluyendo bloques de pensamiento (etiquetas think), definiciones de herramientas, llamadas y resultados. Se reservó un 20 % disjunto de cada fuente (223 documentos, 652K tokens) para la evaluación KL. La cobertura de expertos enrutados es de una mediana de 67.764 filas por experto; 35 de los 10.240 expertos no recibieron ninguna fila y 2 nunca se enrutaron.

## Capacidades

- Proporciona las estadísticas de activación necesarias para ejecutar GPTQ sobre Qwen4-35B-A3B sin recalcular la calibración.
- Compatible con `rad-convert` mediante `calib=$CALIB` en una receta; también legible por cualquier herramienta que implemente el formato RADGRAM2.
- Cubre todas las lineales cuantizables: atención, SSM, salida, expertos enrutados (gate/up y down) y experto compartido, además de la entrada del `lm_head`.
- Soporta calibración por experto individual para `ffn_down_exps`, con retroceso automático a la Gram agrupada por capa cuando no hay Gram por experto.
- El corpus subyacente cubre chat multilingüe, código, razonamiento matemático, function calling y documentos largos.
- No genera texto ni realiza inferencia: es material auxiliar de cuantización.

## Casos de uso

- Reproducir las cuantizaciones IQ5R e IQ6R del autor: usar estas Gram como entrada de `rad-convert` con la misma receta permite regenerar los contenedores publicados y verificar su fidelidad.
- Generar cuantizaciones GPTQ propias de Qwen4-35B-A3B: en lugar de ejecutar el corpus de calibración completo sobre el modelo en BF16 (millones de tokens, dos GPU), se reutilizan las Gram ya registradas.
- Auditar el proceso de calibración: inspeccionar la procedencia de cada Gram (campo de filas acumuladas y dominio en la cabecera RADGRAM2) para validar que la calibración se hizo sobre activaciones del propio modelo.
- Investigación en cuantización: comparar el efecto de distintas Gram (por experto frente a agrupada) sobre el error de reconstrucción por capa en un MoE de 40 capas.
- Ajuste fino de recetas de cuantización: probar distintos rangos o configuraciones por capa reutilizando las mismas estadísticas de activación, sin repetir el coste de calibración.
- Desarrollo de herramientas compatibles: implementar lectores del formato RADGRAM2 y validarlos contra estas matrices, que cubren todos los tipos de lineal del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una evaluación KL sobre el 20 % reservado del corpus (223 documentos, 652K tokens), cuyos resultados se encuentran en los repositorios de los modelos cuantizados, no en este.

## Requisitos de hardware

- Almacenamiento: 17,2 GB de repo; los tar de expertos deben extraerse en el mismo directorio plano antes de usar `rad-convert`, lo que incrementa el espacio en disco necesario.
- VRAM para uso: las Gram se leen durante la conversión, no requieren cargar el modelo en BF16; el consumo depende de la herramienta de conversión y del tamaño de las matrices por capa.
- GPU recomendadas: no disponible para la conversión; la calibración original se registró con TP2 sobre dos Radeon R9700.
- No cabe en consumer GPU como modelo: no es un checkpoint de inferencia.
- Despliegue: `rad-convert` (motor radiance); cualquier herramienta que implemente el formato RADGRAM2.

## Comparativa con modelos similares

| Repositorio | Contenido | Modelo base | Licencia | Uso |
|---|---|---|---|---|
| gostar77/qwen4-35b-a3b-hessians | Gram de calibración (RADGRAM2/safetensors) | Qwen4-35B-A3B | apache-2.0 | Entrada para GPTQ |
| gostar77/qwen4-35b-a3b-iq5r-df2 | Cuantización IQ5R | Qwen4-35B-A3B | no disponible | Inferencia |
| gostar77/qwen4-35b-a3b-iq6r-df2 | Cuantización IQ6R | Qwen4-35B-A3B | no disponible | Inferencia |
| StillDeadcode/qwen4-35b-a3b-iq8r-rtn | Cuantización IQ8R (RTN) | Qwen4-35B-A3B | no disponible | Inferencia |

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: contiene estadísticas de calibración, no pesos.
- Las Gram están ligadas al checkpoint BF16 concreto de Qwen4-35B-A3B y a la plantilla de chat usada; recalcular sobre otro checkpoint o plantilla invalida su correspondencia.
- La cobertura de expertos no es completa: 35 de 10.240 expertos no acumularon filas y 2 nunca se enrutaron; `rad-convert` retrocede a la Gram agrupada en esos casos.
- El corpus de calibración no se redistribuye por incompatibilidades de licencia (CC-BY-NC-4.0 en no_robots, ODC-BY en WildChat, CC-BY-SA en Wikipedia); solo se publican las Gram y los scripts de reconstrucción.
- Las respuestas del corpus las generó el propio modelo, por lo que los sesgos y errores del modelo base quedan reflejados en las activaciones de calibración.
- La licencia apache-2.0 del repo no exime de verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- El formato RADGRAM2 es específico del ecosistema radiance; otras herramientas GPTQ necesitan un lector compatible o conversión previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-hessians
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización IQ5R: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2
- Cuantización IQ6R: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-df2
- Contenedor IQ8R usado para la calibración: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
