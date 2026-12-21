# Gamow/Prime-FM

## Resumen

Prime-FM es un modelo de aprendizaje profundo para el diseno de guias de edicion genomica (pegRNA y epegRNA) en edicion de bases ("prime editing"). Lo desarrolla Gamow Labs y se publica en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje: es un modelo multimodal de atencion cruzada que combina dos modelos fundacionales congelados de acidos nucleicos, structRFM (RNA, 86,1 M de parametros) y Evo 2-7B (DNA), con una cabeza ligera de prediccion de 1,58 M de parametros.

El problema que resuelve es la prediccion y el ranking de resultados de edicion: dado un conjunto de guias candidatas para un locus, estima la distribucion de tres resultados de secuenciacion (edicion pretendida, indel no pretendido y no editado) junto con incertidumbre epistemica de 5 pliegues (`pred_edit_std`). Es relevante porque elimina las llamadas de plegado de RNA con ViennaRNA por guia: la variante por defecto procesa 300 guias en 1,20 s en una A100 (2,71 s en una L4) y alcanza un coeficiente de correlacion global de Spearman de 0,878 en el conjunto de test oficial retenido (n = 22.333).

La version actual es la v2.0.0, que sustituye el backbone de RNA EVA-1.4B por structRFM y anade 64 caracteristicas de atencion de pares anatomicos SgMLM calculadas en GPU. El modelo se distribuye como pesos safetensors de 5 pliegues con un config.json y escaladores autocontenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atencion cruzada multimodal sobre backbones congelados: structRFM (RoFormer bidireccional de 12 capas, 768 de dimension) para RNA y Evo 2-7B para DNA, con cabeza de prediccion ligera |
| Parametros totales | 1,58 M en la cabeza de prediccion de la variante por defecto (los backbones structRFM de 86,1 M y Evo 2-7B se usan congelados) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en 5 pliegues) |
| Idiomas soportados | No aplica (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`checkpoints/<variant>/fold_{0..4}.safetensors`) con `config.json` |

Variantes publicadas en v2.0.0:

| Variante | Parametros | Backbones | Biofisica | Latencia A100 (300 guias) |
|---|---|---|---|---|
| `prime-fm` (por defecto) | 1,58 M | structRFM + Evo 2-7B | `fast24` (0 plegados de RNA) | 1,20 s |
| `prime-fm-cofold` | 1,58 M | structRFM + Evo 2-7B | `cofold36` (Spacer y Tail) | 3,22 s |
| `prime-fm-rna-only` | 1,35 M | structRFM (SDPA, 0 DNA) | Ninguna | 0,24 s |
| `prime-fm-v1-eva` | 1,83 M | EVA-1.4B + Evo 2-7B | `full39` | 25,6 s |
| `prime-fm-eva-only` | 2,72 M | EVA-1.4B L0 (0 DNA) | Ninguna | 1,03 s |

## Arquitectura y entrenamiento

La arquitectura tiene cuatro componentes. Primero, un flujo bidireccional structRFM de 12 capas que codifica el pegRNA quimerico completo (5'-Spacer-Scaffold-RTT-PBS-[Linker]-[3' Motif]-3') con encuadre `[CLS]{rna}[SEP]`, extrayendo 64 escalares vectorizados de atencion de pares SgMLM que capturan la invasion PBS-Spacer, la integridad RAR/SL1 del andamiaje de Cas9 y el aislamiento de pseudoknots del motivo 3'. Segundo, una codificacion de DNA objetivo de tipo salvaje con Evo 2-7B que se ejecuta una sola vez por locus (`batch_size = 1`) y alinea los tokens RTT 3' a los desplazamientos de homologia posteriores a la edicion (`indel_aligned_rtt_dist=True`) para SNV, inserciones y deleciones.

Tercero, el modulo biofisico: la variante por defecto `fast24` usa 19 reglas analiticas de secuencia y fusion (Delta G a 37 grados de DNA segun SantaLucia 1998, Tm de RNA:DNA segun Sugimoto 1995, cinetica de tractos U de Pol III) mas 5 caracteristicas de heteroduplex de DNA BPP por locus (`hetbpp`). La variante `cofold36` anade 12 caracteristicas termodinamicas de subseccion (RTT, cola 3' sin motivo y co-plegado bimolecular de Spacer y Tail). Cuarto, un modulo FiLM de contexto biologico descompuesto que modula las representaciones ocultas con 5 interruptores fisicos (`cell_mmr_proficient`, `uses_mlh1dn`, `is_pemax`, `has_motif`, `log(time_days)`) mas un residuo de cribado inicializado a cero que vuelve a cero (`context_id = None`) ante tipos celulares primarios no vistos y tejidos in vivo.

El entrenamiento se realiza sobre un benchmark armonizado de edicion de bases de 320.386 filas repartidas en 45 contextos de linea celular, editor y motivo 3'. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se empleo RLHF o DPO. La innovacion destacable es el esquema de dos etapas con `cofold_top_k=15`: la variante por defecto puntua todos los candidatos sin llamadas a ViennaRNA en la primera pasada (1,20 s), calcula 12 caracteristicas cortas de co-plegado de Spacer y Tail para los 15 finalistas (+98 ms en 12 nucleos de CPU) y repuntua con `prime-fm-cofold`, logrando un 100,0 % de acuerdo en Top-1 y Top-3 con la variante completa sin volver a ejecutar structRFM ni Evo 2.

## Capacidades

- Prediccion de la distribucion completa de tres resultados de secuenciacion: P(edicion pretendida), P(indel no pretendido) y P(no editado).
- Estimacion de incertidumbre epistemica mediante 5 pliegues (`pred_edit_std`).
- Ranking de guias candidatas para pegRNA y epegRNA por locus.
- Codificacion conjunta de RNA quimerico (structRFM) y DNA objetivo (Evo 2-7B) con atencion cruzada.
- Alineamiento de tokens RTT a desplazamientos de homologia para SNV, inserciones y deleciones.
- Caracteristicas biofisicas analiticas sin plegado de RNA (Delta G de DNA, Tm de RNA:DNA, cinetica Pol III).
- Condicionamiento por contexto biologico (proficiencia MMR, uso de MLH1dn, PEmax, presencia de motivo, tiempo en dias) con retorno limpio a cero en contextos no vistos.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Diseno de guias de edicion de bases en pipelines de laboratorio: el modelo puntua y ordena cientos de candidatas pegRNA por locus en 1,20 s en A100, lo que permite seleccionar las 15 mejores para validacion experimental sin ejecutar plegados de RNA costosos.
- Cribado a gran escala de bibliotecas de guias: con 320.386 filas de entrenamiento y 45 contextos, puede aplicarse a bibliotecas de miles de disenos para descartar candidatas con alta probabilidad de indel no pretendido (la variante completa reduce la tasa de "dud" al 0,81 %).
- Priorizacion en edicion in vivo: la prueba zero-shot en higado de raton (n = 19.555) indica que el modelo generaliza a tejidos no vistos, util para seleccionar guias antes de ensayos con animales.
- Integracion en herramientas de diseno asistido: la variante `prime-fm-rna-only` (0,24 s, sin DNA) permite un filtrado rapido preliminar en entornos con recursos limitados antes de pasar a la variante completa.
- Analisis de sensibilidad a contexto celular: los interruptores FiLM permiten evaluar como cambia la prediccion entre lineas celulares proficientes en MMR y deficientes, o con y sin MLH1dn, para adaptar el diseno al sistema experimental.
- Reproduccion y comparacion de backbones: las variantes `prime-fm-v1-eva` y `prime-fm-eva-only` permiten reproducir el diseno 2x2 structRFM frente a EVA-1.4B con la misma cabeza de prediccion.
- Evaluacion de motivos 3' y arquitecturas epegRNA: las caracteristicas de pseudoknot y de co-plegado de Spacer y Tail permiten comparar el efecto de distintos motivos 3' sobre la tasa de edicion.

## Benchmarks y rendimiento

Conjunto de test oficial retenido (n = 22.333 en 22 cribados):

| Modelo | Modo | Rho global | Rho por cribado | Top-1 | Dud |
|---|---|---|---|---|---|
| OptiPrime (2026) | 15 plegados de RNA | 0,818 | 0,677 | 72,6 % | 7,57 % |
| `prime-fm-eva-only` | RNA EVA-1.4B | 0,755 | 0,562 | 74,9 % | 7,30 % |
| `prime-fm-rna-only` | RNA sRFM-86M | 0,805 | 0,652 | 78,1 % | 5,14 % |
| `prime-fm-v1-eva` | EVA + 15 plegados | 0,869 | 0,737 | 83,0 % | 0,81 % |
| `prime-fm` | sRFM + 0 plegados de RNA | 0,878 | 0,753 | 83,7 % | 1,08 % |
| `prime-fm-cofold` | sRFM + Spacer y Tail | 0,882 | 0,756 | 84,6 % | 0,81 % |

Rho dentro del locus (M >= 10 guias por locus): 0,494 para `prime-fm-cofold` y `prime-fm` con `cofold_top_k=15`; 0,484 para `prime-fm-v1-eva`; 0,480 para `prime-fm` con `cofold_top_k=0`; 0,380 para `prime-fm-rna-only`; 0,366 para `prime-fm-eva-only`; 0,325 para OptiPrime.

Validacion cruzada de 5 pliegues OOF (n = 298.053, 45 cribados): `prime-fm-cofold` alcanza Rho global de 0,897 y Rho dentro del locus de 0,575; `prime-fm` alcanza 0,896; ambos superan a OptiPrime en 45 de 45 cribados.

Prueba zero-shot in vivo en higado de raton (OOD, n = 19.555): la informacion disponible esta truncada en la tabla de resultados, por lo que no se pueden reportar las cifras completas de esta prueba.

## Requisitos de hardware

- La cabeza de prediccion es muy ligera (1,58 M de parametros), pero la inferencia requiere cargar los backbones congelados: structRFM (86,1 M) y Evo 2-7B. El tamano del repositorio es de 0,3 GB, por lo que los backbones se descargan por separado.
- VRAM estimada para inferencia: no disponible de forma explicita; Evo 2-7B en precision completa requiere del orden de 14-16 GB, y structRFM unos 0,4 GB en FP32.
- GPU recomendadas: A100 (1,20 s para 300 guias en la variante por defecto) y L4 (2,71 s). No se han publicado mediciones para RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: el modelo usa la libreria PyTorch y se carga con `PrimeFMEnsemble.from_pretrained("Gamow/Prime-FM", variant=..., revision=...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 1,20 s (300 guias, A100) para `prime-fm`; 3,22 s para `prime-fm-cofold`; 0,24 s para `prime-fm-rna-only`; 25,6 s para `prime-fm-v1-eva`. El esquema de dos etapas con `cofold_top_k=15` suma 98 ms en 12 nucleos de CPU para los 15 finalistas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rho global (test) | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `prime-fm` (Gamow) | 1,58 M (cabeza) + backbones congelados | No disponible | 0,878 | 83,7 % | Apache 2.0 | Hugging Face |
| `prime-fm-cofold` (Gamow) | 1,58 M (cabeza) + backbones congelados | No disponible | 0,882 | 84,6 % | Apache 2.0 | Hugging Face |
| `prime-fm-rna-only` (Gamow) | 1,35 M (cabeza) + structRFM | No disponible | 0,805 | 78,1 % | Apache 2.0 | Hugging Face |
| OptiPrime (2026) | No disponible | No disponible | 0,818 | 72,6 % | No disponible | No disponible |

La comparativa se limita a las variantes del propio modelo y a OptiPrime, el unico competidor con cifras reportadas en la informacion disponible. No se dispone de datos de otros modelos de diseno de guias de edicion de bases para ampliar la tabla.

## Limitaciones y advertencias

- El modelo predice resultados de edicion de bases, no genera secuencias ni texto; no debe emplearse fuera de ese dominio.
- La generalizacion a contextos no vistos depende del mecanismo de retorno a cero del modulo FiLM: en tipos celulares primarios no vistos y tejidos in vivo, la modulacion de contexto se anula, lo que puede reducir la precision respecto a lineas celulares conocidas.
- La prueba zero-shot in vivo en higado de raton presenta resultados truncados en la informacion disponible; no se puede confirmar su rendimiento completo en ese escenario.
- La variante por defecto `prime-fm` omite los plegados de RNA de ViennaRNA y usa reglas biofisicas analiticas; la variante `prime-fm-cofold` es mas precisa (Rho 0,882 frente a 0,878) a costa de mayor latencia.
- El rendimiento se ha medido sobre un benchmark armonizado concreto (320.386 filas, 45 contextos); el comportamiento fuera de esa distribucion de lineas celulares, editores y motivos no esta caracterizado.
- No se han publicado datos sobre sesgos, tasas de alucinacion (no aplica en sentido estricto) ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- La version v1.0.0 con EVA-1.4B esta archivada en una etiqueta git; los usuarios deben fijar `revision="v1.0.0"` para reproducir esos resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Gamow/Prime-FM
- Backbone de RNA structRFM: https://huggingface.co/heqin-zhu/structRFM
- Backbone de DNA Evo 2-7B: no disponible en la informacion proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada
