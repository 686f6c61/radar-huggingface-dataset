# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun` es un modelo de lenguaje experimental de 83,7 millones de parametros desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto `semsimula`. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, con inferencia sin atencion y memoria constante. Se entrena sobre codigo Python de CodeParrot y forma parte de un estudio de ablacion de mecanismos pre-registrado (denominado "ladder study", generacion 3).

El modelo concreto de esta ficha es la "pantalla A" (screen A) de una investigacion sobre pozos muertos (*dead wells*) en el banco de potenciales `V_theta`. Anade un sexto canal de contexto enrutado por contenido respecto al modelo base SO-CODE y aplica una correccion concreta: normalizar a norma unitaria cada canal de contexto antes de que el banco de pozos de `V_theta` lo lea. El resultado es una perplejidad de validacion de 5,95 en el bloque 512, practicamente identica a la del modelo base de cinco canales (6,00), lo que confirma que la correccion funciona pero que el sexto canal no aporta ganancia adicional.

Su relevancia es fundamentalmente de investigacion: documenta un resultado negativo reproducible sobre arquitecturas no-transformer y sirve como referencia para quien estudie modelos basados en energia, potenciales escalares o alternativas a la atencion con memoria constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atencion, basado en potencial escalar anisotropo gaussiano y mecanica lagrangiana (PARFLM, con integrador BAOAB y geometria riemanniana) |
| Parametros totales | 83.690.702 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible explicitamente; las evaluaciones se realizan con bloque de 512 tokens y el modelo dispone de canales de contexto enrutados por contenido |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; no se documentan formatos GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 0,3 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PARFLM de `semsimula`: un modelo de lenguaje "conservativo" que sustituye la atencion por un banco de pozos de potencial `V_theta` con un potencial gaussiano anisotropo, integrado mediante un esquema BAOAB sobre una metrica de Jacobi (geometria riemanniana). La inferencia es libre de atencion y de memoria constante. La variante de esta ficha incorpora seis canales de contexto enrutados por contenido; la innovacion concreta respecto al modelo base SO-CODE es escalar cada canal a norma unitaria antes de que el banco de pozos lo lea, con `V_theta` a su tasa de aprendizaje completa. Esta correccion evita que los pozos de la capa 1 "mueran" (se alejen de los estados y dejen de recibir gradiente).

El entrenamiento se realizo sobre exactamente 315.392.000 tokens de CodeParrot (`codeparrot/codeparrot-clean-train`), en 19.250 pasos de 32 secuencias de 512 tokens, con un schedule WSD durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje minima. Todos los modelos de la comparativa parten del paso 0 con semilla 0 y los mismos lotes, por lo que las evaluaciones estan emparejadas paso a paso. La evaluacion se hace sobre los primeros 2 millones de tokens de los ficheros de validacion de CodeParrot, con particion a nivel de fichero. El estudio esta pre-registrado y las hipotesis (VA1, VA2, VA3) se declararon antes del entrenamiento completo.

## Capacidades

- Generacion de texto en ingles, orientada especificamente a codigo Python.
- Modelado de lenguaje autoregresivo con perplejidad de validacion de 5,95 en bloque 512.
- Inferencia sin atencion con memoria constante, lo que en teoria permite secuencias largas sin crecimiento del coste de memoria.
- Seis canales de contexto enrutados por contenido (frente a los cinco del modelo base).
- Capacidad de "thinking mode": no disponible.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion reproducible en arquitecturas no-transformer: el modelo sirve como punto de referencia para replicar el estudio de pozos muertos y validar si la normalizacion de canales de contexto evita el colapso de `V_theta` en modelos basados en potencial.
- Estudio de alternativas a la atencion con memoria constante: util para experimentos academicos sobre inferencia de coste de memoria fijo en secuencias largas, comparando frente a transformers de igual presupuesto de tokens.
- Analisis de mecanismos de ablacion: permite medir el coste de eliminar pozos o canales concretos (el autor reporta un coste de eliminacion del +136% en la capa 1) y estudiar la interpretabilidad interna de modelos basados en energia.
- Generacion de codigo Python en entornos de investigacion: con perplejidad 5,95 sobre CodeParrot, puede emplearse para experimentos de completado de codigo siempre que no se requiera calidad de produccion.
- Docencia y divulgacion sobre modelos de energia: ejemplo concreto y reproducible de un modelo de lenguaje lagrangiano, con codigo, notas y celdas de diagnostico publicadas.
- Comparativa controlada de tecnicas de estabilizacion de entrenamiento: el modelo y sus controles (SO-CODE-VTUN, SO-CODE-VTLR, screen B) permiten comparar dos correcciones distintas (normalizacion unitaria frente a reducir la tasa de aprendizaje de `V_theta`) con presupuesto de tokens identico.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion (bloque 512, media de las tres evaluaciones finales de 500 pasos) | CodeParrot clean (Python), split validation | 5,9548 |

Comparativa interna del estudio (perplejidad asentada, bloque 512):

| Modelo | Canales de contexto | Correccion | Pozos capa 1 | Perplejidad | Frente a SO-CODE |
|---|---:|---|---|---:|---:|
| SO-CODE (base) | 5 | — | vivos | 6,00 | — |
| XI6-CODE | 6 | — | muertos | 8,55 | +42,6% |
| Screen B (fix 1) | 6 | LR de `V_theta` x 0,25 | vivos | 5,98 | -0,3% |
| Screen A (este modelo, fix 2) | 6 | entrada a norma unitaria | vivos | 5,95 | -0,7% |
| SO-CODE-VTLR (control fix 1) | 5 | LR de `V_theta` x 0,25 | vivos | 6,09 | +1,6% |
| SO-CODE-VTUN (control fix 2) | 5 | entrada a norma unitaria | vivos | 6,34 | +5,8% |

El mejor checkpoint de este modelo alcanza 5,85 en el paso 16.000. Un GPT-2 emparejado en los mismos tokens de codigo se asienta en 4,96. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 83,7 millones de parametros, en fp32 los pesos ocupan aproximadamente 335 MB; en fp16/bf16 unos 167 MB; en int8 unos 84 MB. El repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un modelo PyTorch no-transformer sin atencion, no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma estandar; el despliegue se realiza cargando los pesos en PyTorch con el codigo del proyecto `semsimula`.
- Latencia y throughput estimados: no disponibles. La arquitectura promete memoria constante en inferencia, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (screen A) | 83,7 M | No disponible (canales de contexto) | 5,95 | CC-BY-4.0 | Hugging Face |
| SO-CODE (base) | 83,7 M (misma familia) | No disponible | 6,00 | CC-BY-4.0 | Hugging Face |
| Screen B (fix 1) | 83,7 M (misma familia) | No disponible | 5,98 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado (mismos tokens de codigo) | No disponible en la informacion | No disponible | 4,96 | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria (modelos de lenguaje conservativos o basados en energia) en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el sexto canal de contexto no aporta mejora sobre el modelo base de cinco canales; la correccion solo evita el deterioro.
- El modelo se asienta en 5,95 frente a 4,96 de un GPT-2 emparejado, por lo que su calidad de modelado es inferior a la de un transformer estandar con el mismo presupuesto de tokens.
- Entrenado exclusivamente en ingles y en codigo Python; no se espera un buen rendimiento en otros idiomas o dominios.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento; no es adecuado para aplicaciones de produccion que requieran esas capacidades.
- Riesgo de alucinacion no evaluado; al ser un modelo de investigacion de 83,7 M de parametros, la generacion de codigo puede ser sintacticamente plausible pero incorrecta.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el modelo es experimental y no se ofrece ninguna garantia de idoneidad.
- El resultado de perplejidad esta marcado como `verified: false` en el `model-index`; procede de la model card del autor y no ha sido verificado de forma independiente.
- No se documentan formatos de cuantizacion ni compatibilidad con motores de inferencia estandar, lo que complica su despliegue fuera del codigo del proyecto.
- La model card esta orientada a un estudio de ablacion concreto y no describe el uso previsto fuera de ese contexto de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Screen B (fix 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Control SO-CODE-VTLR: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Coleccion "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro del estudio: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminacion de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Celdas de diagnostico del ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
