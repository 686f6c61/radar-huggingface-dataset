# kimitonatsu/pronunciada

## Resumen

Pronunciada es un sistema de código abierto para la evaluación de la pronunciación y la detección de errores de pronunciación en diez idiomas, desarrollado por el proyecto moglearn (autor del repositorio en Hugging Face: kimitonatsu). Su objetivo es puntuar la pronunciación de un hablante a nivel de fonema, palabra y frase, comparando el audio con un texto de referencia, con una precisión declarada de nivel de servicio en la nube pero ejecutándose íntegramente en el dispositivo.

El sistema combina el alineador forzado Ciada con un complemento propio construido a partir del modelo ZIPA (`anyspeech/zipa-small-crctc-500k`), un modelo de reconocimiento de voz/alineamiento de aproximadamente 52 MB. El repositorio distribuye el complemento (`addon.onnx`, 20 MB), adaptadores por idioma, calibradores con boosting de gradiente, modelos de prosodia (tonos del mandarín y acento de palabra), modelos de duración vocálica para japonés y clasificadores auxiliares para contrastes consonánticos. El paquete completo de inferencia pesa unos 31 MB y se distribuye mediante `pip`.

Es relevante porque ofrece una alternativa local, sin coste por llamada y con privacidad, a servicios comerciales como Azure Pronunciation Assessment, con resultados declarados superiores en 122 de 163 comparaciones publicadas y sin pérdidas significativas, además de soporte multilingüe e inferencia en CPU de portátil (224 veces más rápida que el tiempo real en lotes, según la model card).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de audio sobre ZIPA (modelo CTC salida pequeña) y alineador forzado Ciada, con adaptadores de salida, calibradores GBDT y clasificadores auxiliares en ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa grabaciones de frases; no se indica límite) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; el tamaño de 31 MB sugiere cuantización interna, no detallada) |
| Idiomas soportados | en, zh, ja, es, fr, de, it, pt, ru, ko (10 idiomas) |
| Licencia | apache-2.0-and-cc-by-sa-4.0 (doble licencia; enlace a docs/LICENSING.md) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Pronunciada no es un modelo único sino un conjunto orquestado de modelos pequeños. La base acústica es el modelo ZIPA (`anyspeech/zipa-small-crctc-500k`), un modelo CTC pequeño de reconocimiento/alineamiento de voz de 52 MB (copia incluida en el repositorio para versiones 1.1.5 a 1.6.0). Sobre esa salida actúa un complemento (`addon.onnx`, 20 MB) que estima cómo se pronunció cada sonido, junto con adaptadores por idioma que corrigen confusiones sistemáticas del modelo de voz, calibradores con boosting de gradiente que convierten la evidencia acústica en probabilidades de aceptación para fonemas, palabras y frases, y un segundo clasificador "judge" (once ficheros de unos 2 MB cada uno) cuyas respuestas se promedian con las de los calibradores.

Se incluyen además módulos especializados: modelos de tonos del mandarín y acento de palabra en `prosody/`, modelo de longitud vocálica para japonés en `length/`, clasificadores sobre capas internas de ZIPA para contrastes consonánticos (por ejemplo, consonantes tensas del coreano) en `coach/`, y variantes nativas aceptadas por idioma en `native/`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Evaluación de pronunciación a nivel de fonema, palabra y frase a partir de audio y texto de referencia.
- Detección de errores de pronunciación (feedback indicando qué sonidos fallan).
- Puntuación por palabra y probabilidad de aceptación por fonema (interfaz `Scorer.score`).
- Soporte multilingüe en diez idiomas: inglés, chino, japonés, español, francés, alemán, italiano, portugués, ruso y coreano.
- Prosodia: tonos del mandarín y acento de palabra.
- Duración vocálica para japonés.
- Clasificación de contrastes consonánticos (p. ej., consonantes tensas del coreano).
- Verificación de variantes nativas aceptadas por idioma.
- Inferencia local en dispositivo (ONNX), sin llamadas a la nube.
- Evaluación por lotes con alto rendimiento (declarado 224× tiempo real en CPU de portátil).

## Casos de uso

- Aplicaciones de aprendizaje de idiomas con retroalimentación fonética: integrar el `Scorer` en una app para dar al usuario puntuaciones por fonema y palabra tras leer una frase, sin depender de servicios en la nube ni incurrir en costes por petición.
- Evaluación en línea para academias y exámenes: procesar grabaciones de alumnos en lote en un servidor modesto (CPU) y comparar automáticamente con el texto esperado, usando el soporte de diez idiomas.
- Fraudes o "shadow reading" en aprendizaje: detectar si un estudiante reproduce de verdad el audio o si la pronunciación presenta errores sistemáticos, empleando la detección de errores por fonema.
- Herramientas de rehabilitación del habla: puntuar repetición de frases terapéuticas y generar informes de evolución por fonema a lo largo del tiempo.
- Integración en editores o plataformas educativas mediante CLI o Python: añadir un botón "evaluar mi pronunciación" en lessons de idiomas usando `pip install pronunciada` y `pronunciada check clip.wav "texto" --lang es`.
- Procesamiento de corpus docentes y control de calidad de audios: identificar clips mal grabados o discrepantes con el texto antes de publicarlos, gracias a la alineación forzada y las probabilidades por palabra.
- Aplicaciones móviles o de escritorio con privacidad de datos: el modelo de 31 MB puede embarcarse en dispositivos (ONNX) sin enviar audio a terceros, importante en contextos escolares o sanitarios.
- Investigación en fonética y ASR: usar los clasificadores de prosodia y contraste consonántico como componentes reutilizables para análisis acústico comparado entre idiomas.

## Benchmarks y rendimiento

La model card reporta comparaciones contra cinco sistemas en evaluaciones con grabaciones reales de aprendices, con puntuaciones de expertos o con distinción nativo/aprendiz. Resumen de las 163 comparaciones: 122 resultados significativamente mejores, 41 empates y ninguno significativamente peor.

| Comparativa (puntuación global) | Idiomas | Pronunciada | Otro sistema |
|---|---:|---:|---:|
| OpenPronounce | 5 | 0,852 | 0,674 |
| OpenPronounce distilled | 1 | 0,860 | 0,828 |
| Azure | 3 | 0,797 | 0,681 |
| Lingolix | 2 | 0,795 | 0,682 |
| TonePerfect | 3 | 0,797 | 0,693 |
| Chivox | 2 | 0,831 | 0,676 |

Comparación detallada de comparaciones significativas (a favor / empate / en contra):

| Sistema | Mejor | Empate | Peor |
|---|---:|---:|---:|
| OpenPronounce | 37 | 21 | 0 |
| Azure | 22 | 7 | 0 |
| OpenPronounce distilled | 16 | 11 | 0 |
| TonePerfect | 18 | 1 | 0 |
| Chivox | 17 | 1 | 0 |
| Lingolix | 9 | 3 | 0 |

Además, contra Azure en 84 pruebas públicas de diez idiomas (mismas grabaciones y transcritos para ambos sistemas), Pronunciada es significativamente mejor en 63 pruebas y Azure en ninguna. En clips de Common Voice votados como correctos/incorrectos por voluntarios, Pronunciada es significativamente mejor que Azure en español, francés y alemán; en japonés estuvo más cerca de una derrota (AUC 0,806 frente a 0,835 de Azure, p = 0,13). Desglose por idioma de comparaciones significativas frente a Azure: inglés 14/5/0, mandarín 11/5/0, japonés 4/2/0, español 6/0/0, francés 5/1/0, alemán 7/0/0, italiano 5/1/0, portugués 4/2/0, ruso 5/1/0, coreano 3/3/0.

No se publican benchmarks clásicos de texto (MMLU, HumanEval, GSM8K) por no ser aplicables a este modelo de audio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete completo de modelos suma unos 31 MB; más el modelo ZIPA (52 MB) en versiones que lo descargan y el espacio en memoria para procesar audio. No requiere GPU.
- GPU recomendadas: innecesaria; funciona en CPU de portátil.
- ¿Cabe en GPU de consumo? Sí, con enorme margen, pero está diseñado para CPU/edge (ONNX).
- Opciones de despliegue: paquete Python `pronunciada` (PyPI), CLI `pronunciada check`, API `Scorer`; ejecución en local, servidor, móvil/edge vía ONNX.
- Latencia y throughput: declarado 224× tiempo real en lotes en una CPU de portátil; no se proporcionan cifras absolutas de latencia por clip.
- Almacenamiento: el repositorio completo ocupa 1,2 GB, pero la distribución vía `pip` incluye solo los modelos actuales salvo la copia de ZIPA (52 MB) para versiones antiguas.

## Comparativa con modelos similares

| Modelo | Idiomas | Tipo | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Pronunciada | 10 (en, zh, ja, es, fr, de, it, pt, ru, ko) | On-device, ONNX + Python | apache-2.0-and-cc-by-sa-4.0 | Hugging Face + PyPI | 122/163 comparaciones mejores; puntuación global 0,797-0,860 según sistema |
| OpenPronounce | 5 | Código abierto | no disponible | no disponible | 0,674 (vs 0,852) |
| OpenPronounce distilled | 1 | Código abierto | no disponible | no disponible | 0,828 (vs 0,860) |
| Azure Pronunciation Assessment | 3 en pruebas comparadas | Servicio en la nube | Propietario | Azure | 0,681 (vs 0,797) |
| Lingolix | 2 | Comercial | Propietario | no disponible | 0,682 (vs 0,795) |
| TonePerfect | 3 | Comercial | Propietario | no disponible | 0,693 (vs 0,797) |
| Chivox | 2 | Comercial | Propietario | no disponible | 0,676 (vs 0,831) |

## Limitaciones y advertencias

- Licencia dual `apache-2.0-and-cc-by-sa-4.0`: es necesario revisar `docs/LICENSING.md` para determinar qué componentes quedan bajo cada licencia, especialmente por las obligaciones de compartición igual (SA) de CC BY-SA 4.0 y su compatibilidad con uso comercial.
- El rendimiento reportado proviene del propio autor; no hay validación independiente en la información disponible.
- En japonés la diferencia frente a Azure no es significativa y estuvo cerca de una pérdida (AUC 0,806 vs 0,835, p = 0,13).
- La cobertura de grabaciones de aprendices evaluadas por expertos públicos es limitada a pocos idiomas; los datos de idiomas adicionales provienen de pruebas con texto modificado y de Common Voice.
- Requiere alineador forzado Ciada y un texto de referencia: no funciona como evaluación de pronunciación sin transcripción esperada.
- Riesgo de alucinación en el sentido de dar puntuaciones seguras en audios muy ruidosos o ininteligibles; no se documenta una estrategia de rechazo.
- Sesgos: no se documentan sesgos por acento, edad o género; los datos de evaluación no detallan su composición demográfica.
- El repositorio pesa 1,2 GB por las copias de modelos antiguos; las versiones nuevas evitan descargar ZIPA, pero la versión antigua lo descarga (52 MB).
- Estado de implementación: el paquete usa la biblioteca propia `pronunciada` (no estándar en el ecosistema Transformers); los flujos de conversión a GGUF u otros formatos alternativos no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/kimitonatsu/pronunciada
- Repositorio GitHub: https://github.com/moglearn/pronunciada
- Sitio web: https://pronunciada.dev
- Benchmark publicados: https://pronunciada.dev/benchmarks/
- PyPI: https://pypi.org/project/pronunciada/
- Licencias: https://github.com/moglearn/pronunciada/blob/main/docs/LICENSING.md
- Alineador Ciada: https://github.com/moglearn/ciada
- Modelo base ZIPA: https://huggingface.co/anyspeech/zipa-small-crctc-500k
