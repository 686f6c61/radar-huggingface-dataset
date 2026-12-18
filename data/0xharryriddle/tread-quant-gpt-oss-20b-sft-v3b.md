# 0xharryriddle/tread-quant-gpt-oss-20b-sft-v3b

## Resumen

Tread-Quant (gpt-oss-20b) SFT v3b es un ajuste fino supervisado (SFT) mediante LoRA del modelo `openai/gpt-oss-20b`, publicado por el usuario 0xharryriddle en el marco de la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado en escribir `solution.py` para tareas sintéticas de investigación sobre datos de mercado, evaluadas por un oráculo ejecutable en un entorno confinado.

El resultado principal del checkpoint es adverso: en el conjunto de evaluación fuera de distribución (trampas eval-out de tres familias no vistas durante el entrenamiento, 90 ítems × 3 semillas = 270 episodios por brazo), el modelo entrenado superó 9/270 episodios (3,3 %), frente a 28/270 (10,4 %) del modelo base sin ajustar y 25/270 (9,3 %) del base con prompting. La decisión preregistrada fue `not_shown`, con una diferencia entrenado − base crudo de −7,04 pp (IC [−11,11, −2,96]).

Se trata, por tanto, de un artefacto de investigación etiquetado explícitamente como *negative result*, relevante para estudiar cómo el SFT verificado por oráculo afecta a la higiene de backtesting en modelos abiertos pequeños, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `openai/gpt-oss-20b`), adaptación LoRA con PEFT |
| Parámetros totales | 20B (según el nombre del modelo base; recuento de parámetros no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Checkpoint BF16 plegado en la raíz del repositorio; base MXFP4 (control de precisión BF16 reportado); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para pesos y adaptador; código Halo bajo Halo License (`LICENSE-HALO.md`) |
| Formato de pesos | safetensors (checkpoint BF16 plegado) y adaptador LoRA en `resume_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` en la revisión fijada `6cee5e81ee83917806bbde320786a8fb61efebee`, con la plantilla de chat Harmony y razonamiento entrenado en el canal `analysis`. El ajuste es exclusivamente SFT mediante LoRA con rango r=32, α=64, tasa de aprendizaje 3e-05 y 2 épocas (758 pasos de optimizador). No incluye etapa GRPO: la recompensa y la puerta de validación se basan únicamente en el resultado pass/fail del oráculo. El candidato evaluado es la exportación de la última época, con el adaptador bloqueado (sha256 `f09f8c49…`) antes de abrir el conjunto final.

Los datos de entrenamiento son el paquete `sft-gpt-oss` (1602 filas: 1514 de entrenamiento y 88 de test), compuesto por 790 trayectorias de referencia de primera parte (bajo `LicenseRef-Halo`), 173 filas aceptadas del profesor `openai/gpt-oss-120b` obtenidas vía Nebius Token Factory (sujetas a los términos suplementarios de Nebius, que prohíben usar las salidas para desarrollar un servicio competidor) y 639 filas de replay de `OpenAssistant/oasst1` (Apache-2.0) regeneradas por el estudiante base en modo generación. Se excluyen explícitamente las salidas de la API de OpenAI.

## Capacidades

- Generación de código Python: el objetivo declarado es escribir `solution.py` para tareas sintéticas de investigación sobre datos de mercado.
- Uso de herramientas: el análisis de fallos registra llamadas de lectura y listado de ficheros (media de 0,05 llamadas read/list por episodio en el modelo entrenado frente a 2,43 en el base).
- Razonamiento en canal `analysis` (plantilla Harmony).
- Ejecución en un sandbox con oráculo ejecutable confinado.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación sobre SFT verificado por oráculo: el modelo sirve para reproducir el experimento de cómo el ajuste supervisado con recompensa pass/fail altera el comportamiento de higiene de backtesting en un modelo abierto de 20B.
- Análisis de resultados negativos: útil como referencia documentada de un efecto adverso de generalización (−7,04 pp en trampas no vistas) para diseñar nuevos experimentos de ajuste.
- Estudio de protocolos de evaluación: el repositorio incluye recibos de evaluación, intervalos Wilson y control de precisión BF16 que pueden reutilizarse como plantilla metodológica.
- Reproducción de pipelines LoRA/PEFT: el adaptador y la receta fijada (r=32, α=64, LR 3e-05, 2 épocas) permiten replicar el entrenamiento sobre el modelo base.
- Evaluación de agentes con tool calling en entornos confinados: el modelo puede ejecutarse en el sandbox Tread-Quant para comparar tasas de éxito frente al base.
- No se recomienda su uso en trading, asesoramiento financiero ni en otros arneses distintos del sandbox de investigación.

## Benchmarks y rendimiento

Resultados publicados en los recibos de `evidence/` (mismo contexto, 3 semillas, split final con hash 16ae667a…, preregistro bc61f2d0…):

| Eval-out trap passes | Entrenado | Base crudo | Base con prompting |
|---|---|---|---|
| Todas las familias | 9/270 | 28/270 | 25/270 |
| purged-cross-validation | 8 | 24 | 18 |
| corporate-actions | 1 | 4 | 7 |
| timestamp-alignment | 0 | 0 | 0 |

Diferencias: entrenado − base crudo = −7,04 pp [−11,11, −2,96] (7 victorias, 26 derrotas sobre pares ítem-semilla); entrenado − base con prompting = −5,93 pp [−9,63, −2,59]. Decisión preregistrada: `not_shown`. Control de precisión: un base BF16 a la misma precisión pasó 26/270 (7/6/13 por semilla), cercano al base MXFP4 crudo, por lo que el cambio de precisión de la exportación entrenada no explica el resultado.

Análisis de fallos: el modelo entrenado ejecutó su solución en 250/270 episodios y pasó el contrato en 93, frente a 46 del base crudo; leyó los ficheros de datos en muchos menos episodios (media 0,05 frente a 2,43 llamadas read/list; 257 de 270 episodios no leyeron ningún fichero).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el modelo base tiene 20B parámetros; el repositorio ocupa 42,7 GB en BF16 plegado).
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; el repositorio usa la librería PEFT y el toolkit Halo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento eval-out traps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tread-Quant gpt-oss-20b SFT v3b | 20B (base) | no disponible | 9/270 (3,3 %) | Apache-2.0 (pesos y adaptador) | Hugging Face |
| `openai/gpt-oss-20b` (base crudo) | 20B | no disponible | 28/270 (10,4 %) | Apache-2.0 | Hugging Face |
| `openai/gpt-oss-20b` (base con prompting) | 20B | no disponible | 25/270 (9,3 %) | Apache-2.0 | Hugging Face |
| `openai/gpt-oss-20b` (control BF16) | 20B | no disponible | 26/270 (9,6 %) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Resultado adverso: el modelo rinde por debajo del base crudo y del base con prompting en las tres familias no vistas; no debe usarse para hacer afirmaciones de integridad de investigación sobre datos held-out.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; el análisis de fallos muestra que el modelo entrenado lee los ficheros de datos en muchos menos episodios que el base (0,05 frente a 2,43 llamadas read/list), lo que sugiere menor verificación empírica.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: pesos y adaptador bajo Apache-2.0, pero el código Halo está bajo Halo License (`LICENSE-HALO.md`); las 173 filas del profesor proceden de Nebius Token Factory, cuyos términos prohíben usar las salidas para desarrollar un servicio competidor.
- Caveats para producción: no usar en trading, asesoramiento financiero ni en arneses distintos del sandbox Tread-Quant; la evaluación usa una semilla de muestreo constante por ejecución, de modo que los ítems no son muestras independientes y los intervalos pareados subestiman la incertidumbre entre semillas (por semilla, eval-out trap passes: entrenado 9/0/0, base crudo 9/5/14, base con prompting 7/6/12 de 90).
- El candidato de reparación v4 no fue bloqueado; solo se evalúa la exportación de la última época.

## Enlaces

- Hugging Face: https://huggingface.co/0xharryriddle/tread-quant-gpt-oss-20b-sft-v3b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Toolkit Halo: https://github.com/whitecircle/halo
