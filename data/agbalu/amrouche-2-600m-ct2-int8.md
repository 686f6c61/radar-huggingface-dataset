# agbalu/Amrouche-2-600M-CT2-int8

## Resumen

Amrouche-2-600M-CT2-int8 es una versión cuantizada a int8 del modelo de traducción neuronal Amrouche-2-600M (615.073.792 parámetros), desarrollado por el usuario agbalu y derivado de pesos de NLLB-600M. Resuelve la traducción bidireccional entre cabileño (taqbaylit, `kab_Latn`), inglés, francés y árabe estándar moderno, un caso de lengua de bajos recursos del grupo amazigh/bereber.

La relevancia de esta versión concreta es su eficiencia: el formato CTranslate2 `int8_float32` reduce el almacenamiento de 1,23 GB (BF16) a 622,60 MB (-49,4 %) y ejecuta 4,9 veces más rápido en CPU de 8 núcleos, bajando la latencia por frase de 631 ms a 155 ms con una pérdida empírica inferior a 0,15 chrF++ macro en FLORES+ devtest. Incluye el vocabulario SentencePiece completo de 256.206 tokens y permite despliegue sin PyTorch ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (derivada de NLLB-600M) |
| Parametros totales | 615.073.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (`int8_float32` via CTranslate2 4.8.5) |
| Idiomas soportados | kab (cabileño, `kab_Latn`), en (`eng_Latn`), fr (`fra_Latn`), ar (`arb_Arab`) |
| Licencia | agbalu-community-model-1.0 (restricciones comerciales; pesos derivados de NLLB sujetos a CC-BY-NC-4.0) |
| Formato de pesos | CTranslate2 (int8), vocabulario SentencePiece de 256.206 tokens |

## Arquitectura y entrenamiento

El modelo base Amrouche-2-600M es un transformer encoder-decoder de traducción con 615.073.792 parámetros, derivado de NLLB-600M y ajustado por agbalu. Esta versión se ha convertido con CTranslate2 4.8.5 aplicando cuantización de pesos `int8_float32`, siguiendo las convenciones de OpenNMT/CTranslate2 Hub.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable de esta release es la propia cuantización int8 con pérdida mínima (menos de 0,15 chrF++ macro) y la inclusión del vocabulario SentencePiece completo para despliegue autónomo en CPU y entornos edge.

## Capacidades

- Traducción bidireccional entre cabileño, inglés, francés y árabe estándar moderno (seis direcciones evaluadas).
- Traducción de lenguas de bajos recursos con normalización ortográfica `kab_Latn`.
- Inferencia en CPU sin dependencias de PyTorch ni Transformers, mediante runtime CTranslate2 (Python o C++ nativo).
- Despliegue en entornos edge y servidores con huella de memoria reducida (622,60 MB de pesos).
- No se documentan capacidades de generación libre, razonamiento, código, matemáticas, visión, tool calling ni agentes; el pipeline declarado es exclusivamente `translation`.

## Casos de uso

- Traducción de documentación oficial y administrativa al cabileño: el modelo traduce inglés, francés y árabe hacia `kab_Latn` con BLEU de 8,55, 6,60 y 6,53 respectivamente, adecuado para borradores que requieren revisión humana.
- Localización de interfaces y contenidos web: al ejecutarse en CPU con 155 ms por frase, puede integrarse en pipelines de build para generar versiones en cabileño de sitios y aplicaciones.
- Subtitulado y traducción de medios audiovisuales: la latencia baja en CPU permite procesar transcripciones por lotes en servidores sin GPU.
- Preservación y digitalización lingüística: útil para instituciones culturales que convierten corpus en francés o árabe al cabileño para archivo y difusión.
- Atención ciudadana multilingüe en la región de Cabilia: despliegue en servidores modestos para traducir consultas entre cabileño, francés y árabe estándar.
- Investigación en lenguas de bajos recursos: punto de partida cuantizado y reproducible para experimentos de evaluación y ajuste fino sobre FLORES+ y corpus propios.
- Despliegue en dispositivos edge sin GPU: el formato CTranslate2 int8 y los 622,60 MB permiten ejecución en equipos con recursos limitados para traducción offline.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre FLORES+ devtest con referencia `kab_Latn` corregida ortográficamente, 1.012 frases por dirección (6.072 en total), medidos con sacrebleu 2.6.0 (chrF++ word order 2, BLEU 13a):

| Direccion | Base NLLB-600M (BF16) | Amrouche-2-600M (BF16) | Amrouche-2-600M-CT2-int8 | Delta cuantizacion | BLEU relativo vs. base |
|---|---|---|---|---|---|
| kab → eng | 39,53 / 17,82 | 42,53 / 20,35 | 42,36 / 20,05 | -0,17 chrF++ | +12,5 % |
| kab → fra | 37,38 / 15,20 | 39,95 / 17,21 | 39,67 / 17,10 | -0,28 chrF++ | +12,5 % |
| eng → kab | 27,51 / 5,90 | 33,24 / 8,56 | 33,21 / 8,55 | -0,03 chrF++ | +44,9 % |
| fra → kab | 26,18 / 4,51 | 31,67 / 6,67 | 31,54 / 6,60 | -0,13 chrF++ | +46,3 % |
| arb → kab | 25,74 / 4,67 | 31,06 / 6,51 | 30,99 / 6,53 | -0,07 chrF++ | +39,8 % |
| kab → arb | 29,49 / 7,05 | 30,83 / 7,22 | 30,60 / 6,99 | -0,23 chrF++ | -0,9 % |
| Macro 6 direcciones | 30,97 / 9,19 | 34,88 / 11,09 | 34,73 / 10,97 | -0,15 chrF++ | +19,4 % |

Evaluación en particiones gold held-out (`test.arrow`), descontaminadas y particionadas por grupos de contenido transitivo:

| Split | Soporte | Amrouche-2-600M (BF16) | Amrouche-2-600M-CT2-int8 | Delta cuantizacion |
|---|---|---|---|---|
| Panel de test held-out (`panel_test_384`) | 384 frases (64/dirección) | 50,73 chrF++ / 30,75 BLEU | 49,89 chrF++ / 29,58 BLEU | -0,84 chrF++ |

## Requisitos de hardware

- VRAM/RAM para inferencia: pesos de 622,60 MB en int8; el modelo cabe holgadamente en memoria de cualquier equipo moderno.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU (4,9 veces más rápido en CPU de 8 núcleos que la versión BF16).
- Cabe en GPU consumer y en CPU sin GPU; el caso de uso principal es ejecución en CPU y entornos edge.
- Opciones de despliegue: runtime CTranslate2 (Python o C++ nativo), siguiendo convenciones de OpenNMT/CTranslate2 Hub; no requiere PyTorch ni Transformers.
- Latencia y throughput: 155 ms por frase en CPU de 8 núcleos (frente a 631 ms en BF16); el autor no publica cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLORES+ macro chrF++) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amrouche-2-600M-CT2-int8 | 615.073.792 | No disponible | 34,73 | agbalu-community-model-1.0 + CC-BY-NC-4.0 upstream | Hugging Face, formato CTranslate2 int8 |
| Amrouche-2-600M (BF16) | 615.073.792 | No disponible | 34,88 | agbalu-community-model-1.0 + CC-BY-NC-4.0 upstream | Hugging Face, formato BF16 |
| Amrouche-2-1.3B-CT2-int8 | 1.380 MB int8 (tamaño de pesos declarado) | No disponible | 38,08 | agbalu-community-model-1.0 + CC-BY-NC-4.0 upstream | Hugging Face, formato CTranslate2 int8 |
| NLLB-600M (BF16) | 600M (aprox.) | No disponible | 30,97 | CC-BY-NC-4.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia restrictiva: agbalu-community-model-1.0 permite uso personal, educativo, de investigación y comunitario no comercial; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren acuerdo comercial aparte.
- Restricción upstream: los pesos derivados de NLLB siguen sujetos a CC-BY-NC-4.0, por lo que un acuerdo comercial con agbalu no autoriza por sí solo el uso comercial de esos pesos.
- Riesgo de alucinación y errores de traducción: los BLEU hacia cabileño (6,53-8,55) son bajos en términos absolutos, lo que indica que las salidas requieren revisión humana en contextos sensibles.
- Limitación de idiomas: solo cubre kab, en, fr y ar; no se documenta soporte de otras lenguas bereberes ni variantes.
- Longitud de contexto no documentada: no hay información sobre el máximo de tokens por segmento.
- Precisión int8: aunque la pérdida es pequeña (-0,15 chrF++ macro en FLORES+), en el panel held-out la caída llega a -0,84 chrF++, mayor que en devtest.
- Benchmarks no verificados: todos los resultados están marcados como `verified: false` en el model-index; proceden del autor.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Amrouche-2-600M-CT2-int8
- Modelo base: https://huggingface.co/agbalu/Amrouche-2-600M
- Modelo hermano 1.3B: https://huggingface.co/agbalu/Amrouche-2-1.3B-CT2-int8
- Licencia: https://huggingface.co/agbalu/Amrouche-2-600M-CT2-int8/resolve/main/LICENSE-MODEL
- Contacto comercial: abderahmane.ainouche.ai@gmail.com
