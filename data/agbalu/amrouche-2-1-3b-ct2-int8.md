# agbalu/Amrouche-2-1.3B-CT2-int8

## Resumen

Amrouche-2-1.3B-CT2-int8 es la version cuantizada a int8 con CTranslate2 de Amrouche-2-1.3B, un modelo de traduccion neuronal de 1.370.638.336 parametros desarrollado por el usuario agbalu para traduccion bidireccional entre cabilo (taqbaylit, `kab_Latn`), ingles, frances y arabe estandar moderno. Deriva de NLLB-1.3B y esta ajustado especificamente para el par de lenguas de bajos recursos cabilo-ingles/frances/arabe, un ambito en el que los modelos multilingues genericos rinden de forma notablemente inferior.

La relevancia de esta release radica en la eficiencia: la cuantizacion `int8_float32` reduce el almacenamiento de pesos de 2,74 GB (BF16) a 1,38 GB (-49,6%) manteniendo una perdida empirica inferior a 0,15 chrF++ macro en el conjunto completo de evaluacion FLORES+ (6.072 frases). El modelo se distribuye en formato CTranslate2 con el vocabulario SentencePiece completo de 256.206 tokens, lo que permite despliegue en CPU sin PyTorch ni Transformers.

El rendimiento declarado por el autor en FLORES+ devtest es de 38,08 chrF++ macro en las seis direcciones, frente a 35,30 del NLLB-1.3B base, con una mejora relativa de BLEU del 13,8% de media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (derivado de NLLB-1.3B) |
| Parametros totales | 1.370.638.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (`int8_float32` en CTranslate2) |
| Idiomas soportados | kab (taqbaylit), en, fr, ar (arabe estandar moderno) |
| Licencia | agbalu-community-model-1.0; pesos derivados de NLLB sujetos a CC-BY-NC-4.0 |
| Formato de pesos | CTranslate2 (formato binario, libreria `ctranslate2` 4.8.5) |
| Vocabulario | SentencePiece con 256.206 tokens |
| Tamano del repositorio | 1,4 GB (pesos int8: 1,38 GB) |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder derivado de NLLB-1.3B, ajustado por el autor para traducir entre cabilo y tres lenguas de mayor cobertura. No hay informacion publicada en la model card sobre el numero de tokens de entrenamiento del ajuste, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; esos datos figuran como no disponibles. La model card si indica que los pesos derivados de NLLB conservan la restriccion CC-BY-NC-4.0, lo que confirma el linaje del modelo.

La contribucion tecnica de esta release es la conversion a CTranslate2 4.8.5 con cuantizacion `int8_float32`. Segun el autor, sobre CPUs de 8 nucleos estandar el modelo ofrece una aceleracion de throughput de 7,1x y reduce la latencia de frase unica de 958 ms (BF16) a 206 ms (4,7x menor). Se sigue la convencion de repositorio de OpenNMT/CTranslate2 Hub e incluye el vocabulario SentencePiece para ejecucion con runtimes de Python o C++ nativo sin dependencias de PyTorch ni Transformers. Existe un modelo hermano, Amrouche-2-600M-CT2-int8, con 622,6 MB en int8, 155 ms de latencia y 34,73 chrF++ macro en FLORES+, destinado a dispositivos de borde.

## Capacidades

- Traduccion bidireccional entre cabilo (`kab_Latn`) e ingles, frances y arabe estandar moderno (seis direcciones evaluadas).
- Traduccion inversa hacia cabilo (en->kab, fr->kab, ar->kab) con el mismo modelo.
- Despliegue en servidor de traduccion via CTranslate2 (`ctranslate2` server) en CPU.
- Ejecucion sin PyTorch ni Transformers, con runtimes de Python o C++ nativo.
- Inferencia en dispositivos de borde y entornos sin GPU.
- No se documentan capacidades de generacion abierta, razonamiento, codigo, tool calling, vision, audio ni modo thinking; la pipeline declarada es exclusivamente `translation`.

## Casos de uso

- Traduccion oficial y administrativa cabilo-ingles/frances: el modelo puede procesar textos normalizados en alfabeto latino `kab_Latn` con un chrF++ de 47,91 en kab->eng, adecuado para la localizacion de documentos institucionales.
- Digitalizacion de contenidos educativos en cabilo: conversion de materiales escolares en ingles o frances hacia cabilo con 35,15 chrF++ (en->kab) y 33,45 chrF++ (fr->kab), en un contexto de bajos recursos donde los modelos genericos no cubren bien la lengua.
- Localizacion de software y sitios web: integracion del servidor CTranslate2 en pipelines de CI/CD para generar cadenas traducidas de UI al cabilo, con latencia de 206 ms por frase en CPU de 8 nucleos.
- Atencion al ciudadano en entornos sin GPU: al ejecutarse en CPU sin dependencias de PyTorch y con 1,38 GB de pesos, es desplegable en servidores modestos y en dispositivos de borde con el modelo hermano de 600M.
- Traduccion comunitaria de contenido cultural y literario: uso en proyectos abiertos que requieren una licencia comunitaria (uso personal, educativo, investigacion y comunitario gratuito) con opcion de acuerdo comercial.
- Investigacion NLP de bajos recursos: como baseline o modelo de referencia para experimentar con el par cabilo-arabe (32,70 chrF++) e integrarlo en evaluaciones FLORES+.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados) sobre FLORES+ devtest, 1.012 frases por direccion (6.072 en total), con `sacrebleu` 2.6.0 (chrF++ con orden de palabras 2, BLEU con tokenizacion `13a`):

| Direccion | NLLB-1.3B base BF16 (chrF++ / BLEU) | Amrouche-2 BF16 (chrF++ / BLEU) | Amrouche-2 CT2-int8 (chrF++ / BLEU) | Delta cuantizacion |
|---|---|---|---|---|
| kab -> eng | 44,60 / 23,06 | 47,78 / 25,81 | 47,91 / 25,89 | +0,13 chrF++ |
| kab -> fra | 42,00 / 19,46 | 44,64 / 21,68 | 44,52 / 21,65 | -0,12 chrF++ |
| eng -> kab | 31,53 / 7,74 | 35,26 / 9,90 | 35,15 / 9,93 | -0,11 chrF++ |
| kab -> arb | 33,78 / 9,64 | 34,98 / 10,19 | 34,75 / 10,06 | -0,23 chrF++ |
| fra -> kab | 30,21 / 6,33 | 33,53 / 7,65 | 33,45 / 7,64 | -0,08 chrF++ |
| arb -> kab | 29,69 / 6,24 | 33,13 / 7,54 | 32,70 / 7,36 | -0,43 chrF++ |
| Macro 6 direcciones | 35,30 / 12,08 | 38,22 / 13,80 | 38,08 / 13,75 | -0,14 chrF++ |

El model-index declara ademas los valores por direccion de la release int8 (que coinciden con la tabla anterior): kab->eng 47,91 chrF++ / 25,89 BLEU; kab->fra 44,52 / 21,65; eng->kab 35,15 / 9,93; kab->arb 34,75 / 10,06; fra->kab 33,45 / 7,64; arb->kab 32,70 / 7,36.

En particiones de test retenidas (gold test splits descontaminados) el autor reporta para el panel `panel_test_384` (384 frases, 64 por direccion): 53,99 chrF++ / 34,70 BLEU en int8 frente a 54,72 chrF++ / 35,46 BLEU en BF16. Los datos de esta particion quedan interrumpidos en la informacion disponible; no se reportan mas deltas.

## Requisitos de hardware

- VRAM estimada: no aplica, es un release orientado a CPU. El almacenamiento de pesos es de 1,38 GB en int8 (2,74 GB en BF16 de referencia).
- GPU: no se documentan GPU recomendadas; el modelo esta optimizado para CPU y runtimes CTranslate2 sin GPU.
- Consumer GPU: viable por tamano (1,38 GB de pesos) pero la release no incluye configuracion ni datos de rendimiento en GPU.
- CPU: el autor reporta latencia de 206 ms por frase y aceleracion de 7,1x sobre CPU de 8 nucleos estandar (frente a 958 ms en BF16).
- Despliegue: CTranslate2 (`ctranslate2` server) con `int8_float32`, ejecutable con runtimes de Python o C++ nativo; no requiere PyTorch ni Transformers.
- Inferencia en borde: para dispositivos de recursos limitados existe el hermano Amrouche-2-600M-CT2-int8 (622,6 MB, 155 ms de latencia).
- Throughput y latencia en GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Rendimiento declarado (FLORES+) | Licencia | Tamano de pesos |
|---|---|---|---|---|---|---|
| Amrouche-2-1.3B-CT2-int8 | 1.370.638.336 | kab, en, fr, ar | no disponible | 38,08 chrF++ macro (int8) | agbalu-community-model-1.0 + CC-BY-NC-4.0 upstream | 1,38 GB |
| Amrouche-2-1.3B (BF16) | 1.370.638.336 | kab, en, fr, ar | no disponible | 38,22 chrF++ macro | agbalu-community-model-1.0 + CC-BY-NC-4.0 upstream | 2,74 GB |
| NLLB-1.3B base (BF16) | no disponible | no disponible (multilingue) | no disponible | 35,30 chrF++ macro en las 6 direcciones evaluadas | CC-BY-NC-4.0 | no disponible |
| Amrouche-2-600M-CT2-int8 | no disponible (hermano de 600M) | kab, en, fr, ar | no disponible | 34,73 chrF++ macro | agbalu-community-model-1.0 + CC-BY-NC-4.0 upstream | 622,6 MB |

## Limitaciones y advertencias

- Restriccion de licencia: el uso comercial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago separado con el autor (contacto en la model card).
- Doble restriccion upstream: los pesos derivados de NLLB siguen sujetos a CC-BY-NC-4.0; un acuerdo AƔBALU por si solo no autoriza el uso comercial, se necesita tambien permiso del titular de derechos upstream.
- Los ejemplos de uso publicados no conceden permiso comercial.
- Benchmark no verificado: todos los resultados del model-index figuran con `verified: false`; las particiones FLORES+ devtest usan una referencia `kab_Latn` con correccion ortografica propia, lo que complica la comparacion con evaluaciones publicadas de otros modelos.
- Rendimiento asimetrico: las direcciones hacia cabilo rinden mucho peor que las salientes (en->kab 9,93 BLEU, fr->kab 7,64, ar->kab 7,36 frente a kab->eng 25,89), por lo que la generacion hacia cabilo debe revisarse con cuidado.
- Riesgo de alucinacion y errores en nombres propios y terminologia especializada no cuantificado en la informacion disponible; al ser un modelo de traduccion puro, no ofrece moderacion ni trazabilidad de fuentes.
- No hay informacion sobre longitud de contexto o maximo de tokens por segmento; conviene trocear textos largos.
- Alcance limitado a 4 idiomas y un unico pipeline (traduccion); no apto para generacion abierta, razonamiento o herramientas.
- Los datos de la particion `panel_test_384` estan incompletos en la informacion disponible; no se puede verificar la generalizacion en dominios fuera de FLORES+.
- Sesgos linguisticos: al estar entrenado sobre corpus mayoritariamente `Latn` para cabilo, la variante ortografica Tifinagh y dialectos regionales quedan fuera de cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/agbalu/Amrouche-2-1.3B-CT2-int8
- Modelo base (BF16): https://huggingface.co/agbalu/Amrouche-2-1.3B
- Modelo hermano (600M int8): https://huggingface.co/agbalu/Amrouche-2-600M-CT2-int8
- Licencia del modelo: https://huggingface.co/agbalu/Amrouche-2-1.3B-CT2-int8/blob/main/LICENSE-MODEL
- Contacto comercial: mailto:abderahmane.ainouche.ai@gmail.com

No se encontraron otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
