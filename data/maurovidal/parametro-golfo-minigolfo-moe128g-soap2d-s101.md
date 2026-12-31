# maurovidal/parametro-golfo-minigolfo-moe128g-soap2d-s101

## Resumen

`parametro-golfo-minigolfo-moe128g-soap2d-s101` (denominado M2 en la documentación del autor) es un checkpoint de un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por `maurovidal` dentro de la línea de trabajo Parametro Golfo / Minigolfo. Está construido sobre la base `alberti_v4_b_moe128g` y utiliza la arquitectura `Gen27W7ForCausalLM` implementada en `modeling_w7.py`, un fichero derivado a su vez de `alberti-v4` de Iznardo.

El foco del release es el entrenamiento, no la arquitectura en sí: el autor publica una receta híbrida de optimizadores sobre la configuración MoE de 128 expertos, combinando SOAP two-sided en las 72 matrices 2D del tronco, NorMuon con espacio de norma NS-3 en los expertos 3D y AdEMAMix nativo selectivo. Se liberan cinco checkpoints intermedios (ck_010 a ck_100 bajo criterio EMA) de la semilla 101, con un tamaño de repositorio de 14,3 GB.

Es relevante ahora por dos razones: es uno de los pocos releases con evaluación BPB explícita y desglosada por lengua (castellano, catalán, gallego y euskera) sobre un modelo MoE entrenado desde cero o casi desde cero para el ámbito ibérico, y documenta de forma reproducible una combinación de optimizadores poco explorada en MoE. El resultado principal publicado es un BPB ponderado de 0,9481 en el checkpoint final (ck_100, EMA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE, clase `Gen27W7ForCausalLM` (`modeling_w7.py`), 128 expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors, sin GGUF publicado) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Gen27W7ForCausalLM`, derivada de `alberti-v4` de Iznardo, con `modeling_w7.py` idéntico byte a byte al de `Neorichi/parametro-golfo@f8849b39`. La base es `alberti_v4_b_moe128g`, una configuración MoE con 128 expertos y un tronco con 72 matrices 2D. No se han publicado en la informacion disponible el número total de parámetros, parámetros activos por token ni la longitud de contexto.

El entrenamiento de esta semilla 101 utiliza `HybridSOAPW7Optim`: SOAP two-sided completo sobre las 72 matrices 2D del tronco, NorMuon con espacio de norma NS-3 sobre los expertos MoE (tensores 3D) y AdEMAMix nativo selectivo. Se publican cinco checkpoints intermedios (ck_010, ck_025, ck_050, ck_075 y ck_100) seleccionados por criterio EMA.

La evaluación se realizó con `lm-eval 0.4.13` en FP32 con `prefix_token_id=1`, midiendo Bits Per Byte ponderado: 0,9481 en el checkpoint ck_100 EMA, desglosado por lengua como ES 0,8658, CA 0,9384, GL 0,9970 y EU 1,0734. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en castellano, catalan, gallego y euskera.
- Modelado de lenguaje causal con prediccion de siguiente token.
- Capacidad MoE con 128 expertos enrutados, segun la configuracion base `alberti_v4_b_moe128g`.
- Soporte de tool calling / function calling: no disponible en la documentacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo thinking o etiquetas think: no mencionado en la documentacion.

## Casos de uso

- Modelado y filtrado linguistico para las cuatro lenguas peninsulares: evaluar perplejidad y BPB por lengua en corpus de castellano, catalan, gallego y euskera, usando las metricas ya publicadas como linea base reproducible.
- Investigacion de optimizadores para MoE: reutilizar los checkpoints intermedios (ck_010 a ck_100) como referencia para comparar SOAP two-sided, NorMuon y AdEMAMix frente a otras recetas de entrenamiento.
- Generacion asistida en aplicaciones de nicho en catalan, gallego y euskera, donde la oferta de modelos con soporte explicito para esas lenguas es reducida.
- Fine-tuning especifico por dominio linguistico partiendo de un checkpoint intermedio con pesos disponibles y licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.
- Completado y sugerencia de texto en herramientas editoriales multilingues para redaccion en lenguas cooficiales.
- Corpus de evaluacion comparativa: servir como modelo de referencia de la serie Parametro Golfo en estudios sobre coste de entrenamiento y rendimiento por idioma.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB ponderado (ck_100, EMA) | 0,9481 |
| BPB castellano (ES) | 0,8658 |
| BPB catalan (CA) | 0,9384 |
| BPB gallego (GL) | 0,9970 |
| BPB euskera (EU) | 1,0734 |

Evaluacion realizada con `lm-eval 0.4.13`, en FP32 y con `prefix_token_id=1`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible, ni tablas comparativas con modelos similares.

## Requisitos de hardware

- Tamano del repositorio: 14,3 GB en safetensors, repartido en cinco checkpoints; cada checkpoint completo ocuparia del orden de unos pocos GB, aunque el peso exacto por checkpoint no esta disponible.
- VRAM estimada para inferencia: no disponible; depende del numero de parametros, que tampoco se publica. Con pesos de aproximadamente 14,3 GB para el conjunto de checkpoints, la inferencia en FP16 requeriria al menos el doble del tamano de un unico checkpoint en memoria.
- GPU recomendadas: no disponible. Por el perfil de tamano, cabria esperar despliegue en GPU de datacenter (A100, H100) y, segun el peso real de un solo checkpoint, posiblemente en GPUs consumer de gama alta con cuantizacion.
- Cabe en GPU consumer: no disponible; no se han publicado cuantizaciones GGUF ni tablas de compatibilidad.
- Opciones de despliegue: los pesos estan en safetensors y la arquitectura requiere `modeling_w7.py` con codigo personalizado (`trust_remote_code`), por lo que las vias habituales (vLLM, llama.cpp, Ollama, TGI) no estan verificadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parametro-golfo-minigolfo-moe128g-soap2d-s101 | no disponible (MoE, 128 expertos) | no disponible | BPB ponderado 0,9481 (ES/CA/GL/EU) | Apache-2.0 | Hugging Face, safetensors |
| `alberti-v4` (Iznardo, commit f2c477a) | no disponible | no disponible | no disponible | no disponible | Referenciado como base |
| `Neorichi/parametro-golfo` (commit f8849b39) | no disponible | no disponible | no disponible | no disponible | Referenciado como origen de `modeling_w7.py` |
| Otros modelos MoE multilengua peninsular | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados frente a modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado el numero de parametros ni la longitud de contexto, lo que impide dimensionar requisitos de despliegue y casos de uso de contexto largo.
- El euskera presenta el peor BPB de las cuatro lenguas (1,0734 frente a 0,8658 en castellano), lo que sugiere menor calidad relativa en esa lengua.
- No hay benchmarks de tarea (razonamiento, codigo, matematicas) ni evaluaciones de seguridad o sesgo; el unico dato publicado es BPB.
- Riesgo de alucinacion no caracterizado en la informacion disponible.
- La arquitectura requiere codigo personalizado (`modeling_w7.py`), lo que anade dependencia de la implementacion del autor y del commit referenciado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero al ser una obra derivada conviene revisar las condiciones de los modelos base (`alberti-v4`, `Neorichi/parametro-golfo`).
- Los checkpoints intermedios corresponden a una unica semilla (101), por lo que no hay estimacion de varianza entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/maurovidal/parametro-golfo-minigolfo-moe128g-soap2d-s101
- Referencia a `Neorichi/parametro-golfo` (commit f8849b39): https://huggingface.co/Neorichi/parametro-golfo
- Referencia a `alberti-v4` de Iznardo (commit f2c477a): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
