# Byeong-gu/HanjariNova-OF3-ki-v0.1-alpha

## Resumen

HanjariNova-OF3-ki-v0.1-alpha es un checkpoint de pesos afinado y especializado en quinasas, derivado de OpenFold3 y publicado por el autor Byeong-gu bajo licencia Apache 2.0. No es un modelo de lenguaje: es un modelo de prediccion de estructura de proteinas y complejos proteina-ligando, orientado a descubrimiento de farmacos y, en concreto, a complejos quinasa-ligando y a la estabilidad de poses de ligandos generados de novo.

Se distribuye como un unico fichero de pesos EMA aplanados (`ema.params`, 4.890 tensores, aproximadamente 2,2 GB) pensado para pasarse directamente al parametro `--inference_ckpt_path` de `run_openfold predict` sin desempaquetado adicional. La linea de ascendencia es `HanjariNova-OF3-v0.1-alpha` seguida de un ajuste fino sobre quinasas en la epoca 439 / paso global 440.

Su relevancia actual radica en que reduce fallos tipicos de la prediccion de poses en ligandos de novo: segun la model card, elimina los giros de 180 grados del ligando (0/5 frente a 2/5 del OpenFold3 base en el objetivo 9V3B) y disminuye la varianza entre muestras de difusion, manteniendo una precision de bolsillo de quinasa comparable o mejor que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenFold3 (modelo de prediccion de estructura proteica con modulo de difusion para ligando; detalles de capas no disponibles) |
| Parametros totales | no disponible (4.890 tensores, ~2,2 GB en pesos EMA aplanados) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en el formato nativo `.pt` del checkpoint) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), diccionario de estado aplanado con pesos EMA (`ema.params`) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de OpenFold3 ajustado de forma especifica para quinasas. El linaje declarado es `HanjariNova-OF3-v0.1-alpha` y, a partir de el, un ajuste fino sobre quinasas que finaliza en la epoca 439 / paso global 440, con pesos EMA (media movil exponencial) exportados como diccionario de estado plano. La libreria asociada es `openfold3` y la inferencia se ejecuta con `run_openfold predict`, con soporte de muestras de difusion (`--num_diffusion_samples`, por ejemplo 5) y control de plantillas (`--use_templates false`).

No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO, que en este dominio no aplican del mismo modo que en modelos de lenguaje. La innovacion tecnica destacable es la propia especializacion en quinasas combinada con la exportacion de pesos EMA aplanados para uso directo en el CLI, que elimina pasos manuales de desempaquetado del checkpoint.

## Capacidades

- Prediccion de estructura de proteinas y de complejos proteina-ligando con OpenFold3.
- Especializacion en nucleos de quinasa y bolsillos de union a ligando (evaluado en 9ZKG/A1C2O y en el control no quinasa 22XI/A1MD1).
- Generacion de poses de ligando mediante muestras de difusion multiples (5 muestras por objetivo en los benchmarks publicados).
- Estabilidad de orientacion de ligandos generados de novo: 0 de 5 giros de 180 grados en el objetivo 9V3B/LDP.
- Funcionamiento con MSA precalculado (`MSA-on`) y con entrada de secuencia unica (`NO-MSA`), con rendimiento degradado en este ultimo caso.
- Uso en flujos automatizados o agenticos por CLI, sin token ni gating de descarga.
- No es un modelo de texto, codigo, vision ni audio.

## Casos de uso

- Cribado virtual de ligandos sobre quinasas: el modelo predice el complejo quinasa-ligando con precision de bolsillo (PktCA medio de 0,598 A en 9ZKG/A1C2O) y puede integrarse en un pipeline de evaluacion masiva de candidatos.
- Diseno de ligandos de novo: gracias a la reduccion de giros de 180 grados (0/5 en 9V3B) y a una desviacion de angulo media de 20,5 grados, es adecuado para priorizar poses estables antes de sintesis.
- Priorizacion de compuestos en descubrimiento de farmacos: se ejecuta `run_openfold predict` sobre lotes de consultas JSON con MSA precalculado y se ordena por ipTM y RMSD del bolsillo.
- Validacion de estructuras cristalograficas o criogenicas: comparar la prediccion del complejo quinasa-ligando con la estructura experimental para detectar poses alternativas antes de refinar.
- Analisis de interacciones ligando-bolsequences de quinasa en estudios de mecanismo: el modelo permite inspeccionar la colocacion del ligando en el sitio activo con baja varianza entre muestras.
- Integracion en flujos automatizados de laboratorio: la descarga sin gating (`hf download`) y la ejecucion por CLI permiten encadenarlo en scripts de evaluacion o agentes que lancen predicciones bajo demanda.
- Evaluacion comparativa de checkpoints: sirve como referencia especializada frente al OpenFold3 base y al HanjariNova general para decidir que checkpoint usar segun el objetivo sea quinasa o no.

## Benchmarks y rendimiento

Los datos provienen de la model card: semilla 101, 5 muestras de difusion, sin plantillas, con MSA precalculado salvo en la seccion NO-MSA.

Canonical kinase core (9ZKG / A1C2O, Pocket CA 41/265, MSA-on):

| Modelo | Best Cent | Mean Cent | Mean PktCA | Mean ipTM |
|---|---:|---:|---:|---:|
| baseline | 0,669 A | 0,897 ± 0,149 A | 0,623 A | 0,9129 |
| hanjarinova | 0,636 A | 0,804 ± 0,167 A | 0,616 A | 0,9309 |
| ki_v0.1_alpha (439-440) | 0,652 A | 0,804 ± 0,151 A | 0,598 A | 0,9104 |

Non-kinase control (22XI / A1MD1, Pocket CA 53/219, MSA-on):

| Modelo | Best Cent | Mean Cent | Mean PktCA | Mean ipTM |
|---|---:|---:|---:|---:|
| baseline | 0,319 A | 0,682 ± 0,211 A | 0,425 A | 0,9349 |
| hanjarinova | 0,655 A | 0,801 ± 0,163 A | 0,414 A | 0,9405 |
| ki_v0.1_alpha (439-440) | 0,258 A | 0,703 ± 0,277 A | 0,417 A | 0,9380 |

De novo binder failure-mode check (9V3B / LDP, Pocket CA 44/120, MSA-on):

| Modelo | Best HA | Mean HA-RMSD | Mean Angle (rango) | 180° Flips | Mean Cent | Mean ipTM |
|---|---:|---:|---:|---:|---:|---:|
| baseline | 1,078 A | 2,805 ± 1,249 A | 76,0° (15,2°-162,0°) | 2 / 5 | 1,426 ± 1,128 A | 0,7912 |
| hanjarinova | 0,951 A | 1,564 ± 0,507 A | 21,3° (11,0°-31,4°) | 0 / 5 | 1,035 ± 0,613 A | 0,8474 |
| ki_v0.1_alpha (439-440) | 1,068 A | 1,372 ± 0,164 A | 20,5° (12,2°-30,4°) | 0 / 5 | 0,878 ± 0,144 A | 0,8502 |

Single-sequence (NO-MSA) stress tests:

| Objetivo | Modelo | Best Cent | Mean Cent | Mean PktCA | Mean ipTM |
|---|---|---:|---:|---:|---:|
| 9zkg_core_nomsa | baseline | 7,512 A | 15,198 ± 7,262 A | 12,555 A | 0,5538 |
| 9zkg_core_nomsa | hanjarinova | 6,864 A | 11,589 ± 3,434 A | 12,459 A | 0,4214 |
| 9zkg_core_nomsa | ki_v0.1_alpha (439-440) | 8,435 A | 12,431 ± 3,314 A | 12,530 A | 0,4606 |
| 22xi_nomsa | baseline | 7,044 A | 15,937 ± 5,421 A | 7,581 A | 0,5843 |
| 22xi_nomsa | hanjarinova | 4,668 A | 14,203 ± 6,506 A | 6,822 A | 0,4942 |
| 22xi_nomsa | ki_v0.1_alpha (439-440) | 11,416 A | 16,839 ± 5,598 A | 7,325 A | 0,4601 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; los pesos ocupan aproximadamente 2,2 GB en el fichero `.pt`, a lo que hay que sumar las activaciones del modelo de difusion y la memoria de los datos de entrada.
- GPU recomendadas: no disponibles de forma explicita en la model card; OpenFold3 se ejecuta tipicamente en GPU CUDA con memoria suficiente para los pesos y las muestras de difusion.
- Encaje en GPU de consumo: no confirmado; requiere validacion con el entorno `openfold3` y el numero de muestras de difusion configurado.
- Opciones de despliegue: CLI `run_openfold predict` con `--inference_ckpt_path` y la libreria `openfold3`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Especializacion | Contexto / entrada | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HanjariNova-OF3-ki-v0.1-alpha | Quinasas | MSA-on y NO-MSA | 0/5 flips en 9V3B; PktCA 0,598 A en 9ZKG | Apache 2.0 | Descarga directa sin gating |
| OpenFold3 baseline | General | MSA-on y NO-MSA | 2/5 flips en 9V3B; PktCA 0,623 A en 9ZKG | no disponible en la informacion | Referencia usada en los benchmarks |
| HanjariNova-OF3-v0.1-alpha | General | MSA-on y NO-MSA | 0/5 flips en 9V3B; PktCA 0,616 A en 9ZKG | no disponible en la informacion | Checkpoint derivado de la misma linea |

## Limitaciones y advertencias

- Los benchmarks se basan en un conjunto reducido de objetivos representativos y en una unica semilla (s101, n=5 muestras de difusion por objetivo), no en una evaluacion completa del PDB.
- Se observa un ligero empeoramiento en el control no quinasa con NO-MSA (22xi_nomsa): Best Cent 11,416 A frente a 7,044 A del baseline, por la especializacion en quinasas.
- En 9zkg_core_nomsa el rendimiento tambien es inferior al del modelo hanjarinova general (Best Cent 8,435 A frente a 6,864 A) y al baseline.
- El rendimiento en entrada de secuencia unica (NO-MSA) es sustancialmente peor que con MSA precalculado en todos los modelos comparados.
- Riesgo de alucinacion estructural: las poses generadas deben contrastarse siempre con OpenFold3 base y con verificaciones estructurales o experimentales independientes antes de cribado en produccion.
- Licencia Apache 2.0 sin gating, por lo que no hay restricciones declaradas de uso comercial en la informacion disponible, aunque conviene revisar las condiciones del modelo base OpenFold3.
- No hay informacion sobre sesgos del modelo ni sobre su comportamiento fuera de quinasas y ligandos pequenos.

## Enlaces

- Hugging Face: https://huggingface.co/Byeong-gu/HanjariNova-OF3-ki-v0.1-alpha
- Sitio web: https://hanjarifold.com
- Sitio web alternativo: https://hanjarifold.net
