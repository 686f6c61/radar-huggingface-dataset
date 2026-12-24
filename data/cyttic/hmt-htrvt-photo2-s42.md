# cyttic/hmt-htrvt-photo2-s42

## Resumen

cyttic/hmt-htrvt-photo2-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en un codificador visual con cabeza CTC, publicado por el usuario cyttic como parte de un estudio de aumento de datos denominado «htr-metrics-transfer» (oleada 1). El identificador indica la combinación de arquitectura `htrvt`, aumento `photo2` y semilla 42, y el modelo esta entrenado sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo a los escritores de desarrollo.

El modelo resuelve el problema de transcripcion de imagenes de escritura manuscrita a texto, en este caso para hebreo (`he`), que es el unico idioma declarado. Su relevancia es acotada pero clara: sirve como punto de comparacion reproducible dentro de un barrido sistematico de tecnicas de aumento (aqui, `photo2`) y como checkpoint ligero (13,8 millones de parametros, ~0,1 GB de repositorio) para experimentar con transcripcion CTC en hebreo.

No dispone de pipeline declarado en el Hub, no tiene descargas ni likes, y la informacion publica se limita a la model card y a los metadatos del repositorio; los detalles completos del estudio remiten a un archivo `results.json` no incluido en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codificador visual con cabeza CTC; la model card no detalla la topologia) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card solo declara las etiquetas `htr` y `ctc`, lo que permite afirmar que el modelo realiza reconocimiento de texto manuscrito con una funcion de perdida CTC sobre una secuencia de caracteres. El identificador `htrvt` sugiere un codificador de tipo Vision Transformer adaptado a HTR, pero la informacion disponible no describe la arquitectura interna, la resolucion de entrada ni el tokenizador de salida.

El entrenamiento se realizo sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo a los escritores reservados para desarrollo, con la variante de aumento `photo2` y semilla 42. No se indica el numero de tokens, el volumen de imagenes, si hubo preentrenamiento adicional ni si se aplicaron etapas de refinamiento. La evaluacion se hizo sobre el conjunto de test HHD Option-B con decodificacion voraz (greedy) y sin modelo de lenguaje, obteniendo CER 0,0639 y WER 0,2846.

## Capacidades

- Transcripcion de texto manuscrito en hebreo a partir de imagenes, mediante decodificacion CTC.
- Decodificacion voraz (greedy) sin modelo de lenguaje externo, tal y como se reporta en la evaluacion.
- Salida a nivel de caracter, apta para calcular CER y WER de forma directa.
- Capacidad de servir como checkpoint de referencia en estudios comparativos de aumento de datos.
- Soporte de tool calling: no disponible.
- Uso en agentes o razonamiento multi-paso: no disponible (no es un modelo de lenguaje generativo).
- Capacidades multilingues: solo hebreo.
- Modo de razonamiento extenso, vision generativa, audio: no disponibles.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo transcribe lineas manuscritas y genera una capa de texto indexable para busquedas sobre fondos documentales, con un CER reportado de 0,0639 como referencia de calidad.
- Reproduccion de experimentos de aumento de datos: al estar identificado por arquitectura (`htrvt`), aumento (`photo2`) y semilla (42), permite replicar o contrastar la contribucion de dicha tecnica frente a otros checkpoints de la misma oleada.
- Linea base ligera en pipelines de HTR: con 13,8 millones de parametros y 0,1 GB de repositorio, puede desplegarse en CPU o en GPU de gama baja como primer filtro antes de modelos mayores.
- Evaluacion comparativa de metricas: sirve para validar herramientas internas de calculo de CER y WER sobre un modelo cuyo resultado publicado (CER 0,0639, WER 0,2846) es verificable.
- Investigacion academica no comercial sobre reconocimiento de escritura semitica: al ser hebreo el unico idioma, es adecuado para estudios de transferencia entre sistemas de escritura sin consonantes vocales explicitas.
- Prototipado rapido en un entorno de pruebas: la ausencia de dependencia de un modelo de lenguaje en la decodificacion simplifica la integracion en scripts de inferencia.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el test HHD Option-B, decodificacion greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,0639 |
| WER | 0,2846 |
| Decodificacion | Greedy |
| Modelo de lenguaje | No utilizado |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 13,8 millones de parametros, los pesos en punto flotante de 16 bits ocupan aproximadamente 28 MB, y algo menos de 30 MB en cuantizacion de 8 bits, mas el estado intermedio del codificador visual y las activaciones.
- GPU recomendadas: cualquier GPU con soporte de PyTorch (para un modelo de este tamano, incluso GTX 1660 o superiores son suficientes); A100 o H100 solo tendrian sentido para procesamiento por lotes masivo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo actual; tambien es viable en CPU.
- Opciones de despliegue: inferencia directa con `transformers`/PyTorch cargando los pesos safetensors; vLLM, llama.cpp u Ollama no son aplicables al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Metrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-photo2-s42 | 13.821.574 | Hebreo | CER 0,0639 / WER 0,2846 (HHD Option-B, greedy, sin LM) | cc-by-nc-sa-4.0 | Repositorio de 0,1 GB, 0 descargas |
| Otros checkpoints de la oleada `hmt-htrvt-*` | no disponible | Hebreo | no disponible | no disponible | Mismos metadatos de autor, no detallados en la informacion proporcionada |
| Modelos HTR genericos (p. ej. TrOCR, Kraken) | no disponible | Multilingue (no hebreo declarado) | no disponible para hebreo | no disponible | no disponible |

La comparativa cuantitativa acaba aqui: no se dispone de cifras publicadas de alternativas evaluadas en el mismo conjunto HHD Option-B, por lo que una comparacion directa de rendimiento no es posible con la informacion disponible.

## Limitaciones y advertencias

- El modelo es especifico de hebreo; no se declara soporte para otros idiomas.
- El resultado reportado corresponde a decodificacion greedy y sin modelo de lenguaje; al anadir un LM o lexicon externo las cifras variarian, por lo que CER 0,0639 no es directamente comparable con sistemas que usan post-procesado linguistico.
- La licencia cc-by-nc-sa-4.0 impide el uso comercial y obliga a compartir igual (share-alike) las obras derivadas, ademas de requerir reconocimiento de autor.
- El riesgo de alucinacion se manifiesta en HTR como sustitucion o eliminacion de caracteres en pasajes degradados; el WER de 0,2846 (mas de una palabra erronea de cada cuatro) indica que la salida requiere revision humana en documentos con valor legal o historico.
- El entrenamiento excluye a los escritores de desarrollo del split, lo que puede reducir la generalizacion a estilos de escritura o dominios fotograficos no representados en `cyttic/hhd-optionb-split`.
- Los detalles tecnicos completos remiten a `results.json`, no presente en la informacion disponible; sin ese archivo no pueden verificarse hiperparametros ni condiciones de entrenamiento.
- El modelo tiene 0 descargas y 0 likes, y fecha de creacion 2026-11-01: es un artefacto de investigacion sin validacion externa conocida.
- No se ha declarado pipeline en el Hub, lo que puede complicar la carga automatica en algunas herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-photo2-s42
- Conjunto de datos citado en la model card: `cyttic/hhd-optionb-split` (sin URL directa en la informacion disponible; tratar como ruta del Hub)
- Archivo de resultados citado: `results.json` (no incluido en la informacion disponible)
- Paper, blog, repositorio de codigo o demo: no disponibles
