# biblissima-textes/papie-latin

## Resumen

pie-thunder-latin es un modelo de etiquetado de secuencias (token classification) especializado en latin clasico, desarrollado por el colectivo biblissima-textes en el marco de las herramientas de humanidades digitales de Biblissima. Resuelve dos tareas fundamentales para la anotacion linguistica de corpus latinos: la lematizacion (asignar el lema de diccionario a cada forma) y el etiquetado morfosintactico (POS tagging), con variantes que anaden siete cabezas morfologicas adicionales (caso, genero, numero, grado, tipo de demostrativo, modo-tiempo-voz y persona).

El modelo no es un transformer generativo, sino una red neuronal recurrente bidireccional (BiRNN) con decodificador de copia sobre entrada a nivel de byte, empaquetada con la libreria pie-thunder. El repositorio aloja cuatro variantes con arquitecturas equivalentes pero distinta configuracion de caracteristicas externas y cabezas de salida. Esta orientado exclusivamente al latin (codigo ISO `la`) y su licencia CC BY 4.0 permite uso comercial con atribucion.

Su relevancia radica en el rendimiento: supera el 97 % de exactitud en lematizacion y el 96 % en POS sobre el conjunto de test de LASLA (179 000 lineas), cifras competitivas para una tarea donde los modelos generativos grandes suelen requerir prompts costosos y producen salidas menos deterministas. El tamano del repositorio (0,1 GB) lo hace desplegable en cualquier maquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRNN bidireccional con decodificador de copia (copy-decoder), entrada a nivel de byte |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | latin (la) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | pie-thunder |
| Pipeline | token-classification |
| Tamano del repositorio | 0,1 GB |
| Variantes | base, collatinus, morph, morph-collatinus |

## Arquitectura y entrenamiento

El modelo emplea una BiRNN con decodificador de copia que opera directamente sobre bytes de entrada, sin tokenizador subword ni caracteristicas externas en las variantes `base` y `morph`. La variante `collatinus` y `morph-collatinus` incorporan caracteristicas candidatas generadas por pycollatinus (el lematizador y analizador morfologico de Collatinus), lo que introduce conocimiento lexico externo en la entrada. La variante `morph` anade siete cabezas de clasificacion morfologica conjuntas: Case, Gend, Numb, Deg, Dis, Mood_Tense_Voice y Person, ademas de lema y POS.

El entrenamiento se realizo sobre los datos de LASLA en su variante "uppercase-enhanced" (lasla-plus), con el tagset LASLA (NOMcom, VER, etc.). Los encliticos se mantienen en un unico token y se lematizan como lema mas marcador interpuesto, siguiendo la convencion de esos datos. La variante `morph` se inicializo por transferencia desde el modelo lema+POS de la variante `base`, sin capas congeladas. Los resultados reportados proceden de una unica ejecucion sin semillas multiples, evaluados sobre el fichero de test de LASLA de 179 000 lineas.

## Capacidades

- Lematizacion de texto latino a nivel de token con exactitud del 97,18 % en la variante base y hasta el 97,57 % en morph-collatinus.
- Etiquetado POS con el tagset LASLA, con exactitud entre el 96,66 % y el 97,12 % segun variante.
- Analisis morfologico conjunto en las variantes `morph` y `morph-collatinus`: caso (94,35-94,45 %), genero (97,44-97,47 %), numero (98,17-98,18 %), grado (98,41-98,48 %), tipo de demostrativo (98,04-98,10 %), modo-tiempo-voz (98,75-98,82 %) y persona (99,77-99,80 %).
- Integracion opcional con pycollatinus para incorporar candidatos lexicos externos como caracteristicas de entrada.
- Tratamiento de encliticos como token unico con lema compuesto.
- Entrada a nivel de byte, lo que evita problemas de vocabulario fuera de dominio en formas latinas poco frecuentes.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente; es un modelo discriminativo de etiquetado.

## Casos de uso

- Anotacion de corpus latinos para investigacion linguistica: el modelo procesa textos completos y devuelve lema y POS por token, adecuado para construir treebanks y corpus anotados con el tagset LASLA de forma reproducible.
- Creacion de indices lematizados en bibliotecas digitales: permite agrupar todas las formas flexivas de un lema bajo una misma entrada de busqueda, mejorando la recuperacion en repositorios de textos clasicos.
- Enriquecimiento de ediciones digitales: integrable en pipelines de publicacion para anadir capas de analisis morfologico a textos TEI-XML, con la variante `morph` aportando caso, genero y numero para desambiguacion.
- Analisis estilistico y metrico: la identificacion de categorias gramaticales y casos facilita estudios de frecuencia, colocaciones y patrones sintacticos en poesia y prosa latinas.
- Desambiguacion lexicografica asistida: combinado con pycollatinus en las variantes `collatinus`, aporta candidatos lexicos que mejoran la precision de lematizacion en formas ambiguas.
- Docencia de latin: generacion automatica de glosas y analisis morfologicos para materiales didacticos, con la ventaja de un modelo ligero que puede ejecutarse en local.
- Preprocesamiento para modelos generativos: la salida lematizada y etiquetada puede alimentar sistemas posteriores de traduccion o recuperacion de informacion especializados en latin.

## Benchmarks y rendimiento

Resultados sobre el fichero de test de LASLA (179 000 lineas), una unica ejecucion sin semillas:

| Metrica | base | collatinus | morph | morph-collatinus |
|---|---|---|---|---|
| lemma_accuracy | 0,9718 | 0,9730 | 0,9746 | 0,9757 |
| pos_accuracy | 0,9666 | 0,9683 | 0,9695 | 0,9712 |
| Case_accuracy | - | - | 0,9435 | 0,9445 |
| Gend_accuracy | - | - | 0,9744 | 0,9747 |
| Numb_accuracy | - | - | 0,9817 | 0,9818 |
| Deg_accuracy | - | - | 0,9841 | 0,9848 |
| Dis_accuracy | - | - | 0,9804 | 0,9810 |
| Mood_Tense_Voice_accuracy | - | - | 0,9875 | 0,9882 |
| Person_accuracy | - | - | 0,9977 | 0,9980 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado el tamano del repositorio (0,1 GB) y la arquitectura BiRNN.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en cualquier GPU consumer y probablemente en CPU con latencia aceptable para procesamiento por lotes.
- Opciones de despliegue: la libreria pie-thunder mediante `from piethunder.hub import from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pie-thunder-latin | BiRNN copy-decoder | la | Lematizacion, POS, morfologia | CC BY 4.0 | Hugging Face |
| Collatinus / pycollatinus | Lematizador basado en diccionario y reglas | la | Lematizacion, morfologia | no disponible en la informacion | Collatinus-web (Biblissima) |
| Modelos generativos multilingues (p. ej. familia Llama, Mistral) | Transformer decoder | multi | Generacion, con lematizacion via prompt | varía | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre pie-thunder-latin y alternativas en la informacion proporcionada. La comparacion con Collatinus es relevante porque las variantes `collatinus` y `morph-collatinus` lo usan como fuente de caracteristicas, no como competidor.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de LASLA en variante uppercase-enhanced; el rendimiento puede degradarse en latin medieval, tardio, vulgar o en textos con ortografia no normalizada.
- Los resultados proceden de una unica ejecucion sin semillas multiples, por lo que no se reporta varianza ni intervalos de confianza.
- La exactitud en caso (94,35-94,45 %) es la metrica mas baja entre las cabezas morfologicas, lo que puede afectar tareas que dependan criticamente de la desambiguacion casual.
- Las variantes `collatinus` y `morph-collatinus` requieren la dependencia externa pycollatinus, lo que complica el despliegue en entornos sin Python o con restricciones de dependencias.
- No es un modelo generativo: no puede producir traducciones, explicaciones ni texto; su uso esta limitado al etiquetado.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar adecuadamente al autor y la fuente.
- No se documentan sesgos especificos, pero al derivar de un corpus acotado (LASLA) puede reflejar las convenciones y sesgos de seleccion de ese corpus.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de lematizaciones incorrectas en formas raras o hapax no representados en el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biblissima-textes/papie-latin
- Collatinus-web (Biblissima): https://outils.biblissima.fr/fr/collatinus-web/
- Referencia de Collatinus-web: OUVRARD, Yves, VERKERK, Philippe (2026). Collatinus-web. Disponible sur: https://outils.biblissima.fr/fr/collatinus-web/
