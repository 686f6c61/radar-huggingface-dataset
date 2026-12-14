# Gamow/Prime-FM

## Resumen

Prime-FM es un modelo fundacional multimodal especializado en el diseno de guias de edicion genomica mediante *prime editing* (pegRNA y epegRNA). Lo desarrolla Gamow Labs y se publica en 2026 bajo licencia Apache 2.0. Resuelve un problema concreto: predecir el resultado de una edicion primaria a partir de la secuencia de la guia y del ADN diana, devolviendo una distribucion de tres resultados (edicion deseada, indel no deseado, sin editar) que permite priorizar candidatos antes de experimentar.

La arquitectura combina dos modelos fundacionales congelados de acidos nucleicos: EVA-1.4B (rama de ARN) y Evo 2-7B (rama de ADN), unidos mediante bloques Transformer bidireccionales con atencion cruzada y un cabezal que incorpora 39 descriptores biofisicos (geometria y termodinamica ViennaRNA). El modelo se distribuye en cinco pliegues de validacion cruzada para calcular incertidumbre epistemica entre pliegues. Es relevante porque reduce el coste experimental del diseno de pegRNA: con 1,71 M de parametros activos en su variante insignia, evalua una rejilla de 500 guias en menos de un segundo en una sola GPU.

Existen tres variantes: `prime-fm` (insignia, 1,71 M de parametros activos por pliegue), `prime-fm-pro` (4,44 M, mayor capacidad y mejor generalizacion fuera de distribucion) y `prime-fm-eva-only` (2,24 M, solo ARN, sin necesidad de ADN diana ni de hardware compatible con FP8 para Evo 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion cruzada bidireccional sobre backbones congelados EVA (ARN) y Evo 2 (ADN) |
| Parametros totales | No disponible de forma agregada; pesos activos por pliegue: 1,71 M (`prime-fm`), 4,44 M (`prime-fm-pro`), 2,24 M (`prime-fm-eva-only`, 1,81 M de cabezal + 430 K de LoRA) |
| Parametros activos | No aplica (no es MoE); los backbones EVA-1.4B, Evo 2-7B y EVA-437M estan congelados |
| Longitud de contexto | No disponible de forma explicita; la ventana de ADN diana es de 96 nt compartidos con el prefijo Espaciador+Scaffold |
| Tipos de cuantizacion | No disponible; pesos distribuidos en safetensors (precisión no especificada) |
| Idiomas soportados | No disponible (modelo de secuencias biologicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 pliegues de validacion cruzada por variante) |

## Arquitectura y entrenamiento

Prime-FM procesa dos flujos de secuencia en paralelo. El flujo de ARN usa EVA-1.4B congelado (capa 19, hebras directa e inversa) para codificar la pegRNA completa transcrita (`5'-Spacer-Scaffold-RTT-PBS-[Linker]-[3' Motif]-3'`), etiquetada con embeddings de region anatomica (Spacer, Scaffold, RTT, PBS, Cap) y desplazamientos de pares de bases relativos al corte. El flujo de ADN usa Evo 2-7B congelado (capa 27) para codificar unicamente el ADN diana wild-type previo a la edicion en el marco de hebra no diana cortada por Cas9, etiquetado con distancia con signo respecto al corte. Como el ADN WT es compartido entre todas las pegRNA candidatas de un locus, Evo 2 se ejecuta una sola vez por locus (`batch_size = 1`) y EVA reutiliza el prefijo compartido de ~96 nt mediante cache KV.

Sobre ambos flujos se aplican bloques Transformer bidireccionales con normalizacion previa y atencion cruzada, de modo que cada base de la extension 3' RTT/PBS atiende a su propio espaciador/scaffold y a la ventana de ADN diana. El pooling atento a regiones se concatena con 39 escalares estandarizados de geometria y termodinamica ViennaRNA/duplex (`biophysics_scaler` en `config.json`). La salida se modula mediante FiLM biologico descompuesto con cinco interruptores fisicos explicitos (`cell_mmr_proficient`, `uses_mlh1dn`, `is_pemax`, `has_motif`, `log(time_days)`) mas un embedding residual de cribado inicializado a cero, que cae a cero (`context_id = None`) en tipos celulares primarios y tejidos in vivo no vistos. El entrenamiento se realizo sobre un benchmark armonizado de 320.386 filas de prime editing en mas de 40 contextos de linea celular, editor y motivo. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Prediccion del simplex de tres resultados de edicion: `P(edicion deseada)`, `P(indel no deseado)` y `P(sin editar)`.
- Ranking de candidatos pegRNA/epegRNA por locus, con estimacion de incertidumbre epistemica entre pliegues (`pred_edit_std`).
- Modelado de contexto biologico mediante cinco interruptores fisicos (proficiencia MMR, uso de MLH1dn, editor PEmax, presencia de motivo, tiempo en dias).
- Generalizacion zero-shot a tejidos in vivo y variantes clinicas humanas no vistas.
- Variante solo ARN (`prime-fm-eva-only`) que no requiere secuencia de ADN diana ni hardware para Evo 2.
- Integracion de termodinamica ViennaRNA (Turner 2004 / Mathews 2004) con alternativa pura en Python.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes: es un modelo de secuencias biologicas.

## Casos de uso

- Diseno de librerias de pegRNA para cribados de alto rendimiento: el modelo puntua rejillas de centenares de guias por locus en menos de un segundo en una GPU, lo que permite priorizar experimentalmente antes de sintetizar la libreria.
- Edicion terapeutica de variantes clinicas: con generalizacion zero-shot a 236.856 variantes ClinVar sin solapamiento, sirve para priorizar estrategias de correccion de mutaciones patogenicas antes de validacion celular.
- Edicion in vivo en tejidos no caracterizados: la variante `prime-fm-pro` mantiene un rendimiento de 86,5 % en Top-1 Yield y 1,85 % de tasa de descartes en higado de raton in vivo, adecuada para programas preclinicos.
- Seleccion de editor y condiciones experimentales: los interruptores FiLM permiten simular escenarios con o sin MLH1dn, PEmax o distintos tiempos de cultivo para elegir la configuracion mas eficiente.
- Filtrado de guias con riesgo de indel no deseado: la prediccion explicita de `P(indel no deseado)` permite descartar candidatos con alta probabilidad de resultado no deseado antes de la validacion.
- Analisis de incertidumbre para control de calidad: la desviacion entre pliegues (`pred_edit_std`) identifica loci donde el modelo no es fiable y conviene validar experimentalmente.
- Despliegue en entornos con recursos limitados: `prime-fm-eva-only` no necesita ADN diana ni GPU compatible con FP8 para Evo 2, lo que facilita su uso en pipelines ligeros de solo ARN.

## Benchmarks y rendimiento

Conjunto de test oficial retenido (*n* = 22.333, 22 cribados celula x editor):

| Modelo | Spearman global | Media por cribado | Dentro de locus (*M* >= 10) | Top-1 Yield | Tasa de descartes @1 | Log Regret Top-1 (bits) |
|---|---|---|---|---|---|---|
| OptiPrime (SOTA 2026) | 0,818 | 0,677 | 0,325 | 72,6 % | 7,57 % | 0,658 |
| `prime-fm-eva-only` | 0,725 | 0,514 | 0,360 | 76,1 % | 5,14 % | 0,560 |
| `prime-fm` | 0,869 | 0,737 | 0,484 | 83,0 % | 0,81 % | 0,333 |
| `prime-fm-pro` | 0,860 | 0,725 | 0,491 | 83,0 % | 2,16 % | 0,349 |

Generalizacion zero-shot fuera de distribucion:

| Benchmark OOD | Modelo | Spearman global | Dentro de locus (*M* >= 5) | Top-1 Yield | Tasa de descartes @1 | Log Regret Top-1 |
|---|---|---|---|---|---|---|
| Higado de raton in vivo (*n* = 19.555) | OptiPrime (sin adaptador) | 0,407 | 0,210 | 57,9 % | 28,40 % | 1,149 bits |
| | `prime-fm` | 0,638 | 0,342 | 86,3 % | 3,70 % | 0,300 bits |
| | `prime-fm-pro` | 0,651 | 0,338 | 86,5 % | 1,85 % | 0,283 bits |
| Variantes ClinVar humanas no vistas (*n* = 236.856) | OptiPrime (5 pliegues) | 0,520 | 0,372 | 48,5 % | 40,11 % | 1,508 bits |
| | `prime-fm` | 0,689 | 0,585 | 74,1 % | 10,25 % | 0,575 bits |
| | `prime-fm-pro` | 0,687 | 0,583 | 73,4 % | 11,33 % | 0,594 bits |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0,2 GB, pero la inferencia requiere cargar los backbones congelados EVA-1.4B y Evo 2-7B, cuyo consumo de memoria no se detalla.
- GPU recomendadas: no disponibles en la informacion proporcionada. Se menciona que `prime-fm` evalua 500 guias en menos de un segundo en una sola GPU, y que `prime-fm-eva-only` no necesita hardware compatible con FP8 para Evo 2.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: libreria PyTorch propia (`prime_fm`), instalable con `pip install "git+https://huggingface.co/Gamow/Prime-FM"`. No se documentan vLLM, llama.cpp, Ollama ni TGI (son modelos de secuencias biologicas, no de lenguaje).
- Latencia y throughput: `< 1 s` por rejilla de 500 guias con `prime-fm` en una GPU; el resto de cifras no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spearman global (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptiPrime (2026) | No disponible | No disponible | 0,818 | No disponible | No disponible |
| `prime-fm` | 1,71 M activos + backbones congelados | No disponible | 0,869 | Apache 2.0 | Hugging Face (Gamow/Prime-FM) |
| `prime-fm-pro` | 4,44 M activos + backbones congelados | No disponible | 0,860 | Apache 2.0 | Hugging Face (Gamow/Prime-FM) |
| `prime-fm-eva-only` | 2,24 M activos + EVA-437M congelado | No disponible | 0,725 | Apache 2.0 | Hugging Face (Gamow/Prime-FM) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual; el riesgo es de predicciones erroneas en contextos biologicos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: el modelo solo procesa secuencias de acidos nucleicos; no soporta lenguaje natural. La ventana de ADN diana es de 96 nt.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones de los backbones congelados EVA y Evo 2, cuyas licencias no se detallan en la informacion disponible.
- Caveats para produccion: las predicciones son probabilisticas y requieren validacion experimental. El contexto biologico de tipos celulares primarios y tejidos in vivo no vistos cae a `context_id = None`, lo que puede degradar la precision. La variante `prime-fm-eva-only` renuncia al ADN diana y obtiene un Spearman global de 0,725, inferior al de las variantes con ADN. La termodinamica exacta requiere instalar ViennaRNA; la alternativa pura en Python puede reducir la precision.

## Enlaces

- Hugging Face: https://huggingface.co/Gamow/Prime-FM
- Instalacion: `pip install "git+https://huggingface.co/Gamow/Prime-FM"`
- Dependencias termodinamicas: `pip install ViennaRNA biopython`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
