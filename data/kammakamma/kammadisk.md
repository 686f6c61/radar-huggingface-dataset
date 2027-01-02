# kammakamma/KammaDisk

## Resumen

KammaDisk (identificador `KAMMA-STA-02`) es un modelo de clasificacion tabular publicado por el usuario kammakamma en Hugging Face, disenado para identificar estrellas jovenes con disco de polvo (discos protoplanetarios) a partir de fotometria en infrarrojo. El modelo combina varios ensembles de arboles con boosting de gradiente entrenados de forma independiente, junto con copias de entrenamiento con entradas faltantes o ruidosas, y promedia sus predicciones. La entrada son magnitudes 2MASS (J, H, K) y WISE (W1, W2, W3, W4) mas las relaciones senal-ruido `w3_snr` y `w4_snr`.

El problema que resuelve es la seleccion de candidatos a estrella joven con exceso infrarrojo dentro de catalogos de campo amplio: el entrenamiento usa 498 estrellas jovenes con disco del catalogo Herbig-Bell como clase positiva frente a 16.194 fuentes vecinas como clase negativa. Con validacion cruzada por region del cielo, el modelo reporta un AUC de 0,984, con un 82 % de recuperacion a un 1 % de falsos positivos y un 93 % a un 5 %. En escenarios de entradas faltantes o mas ruidosas el AUC baja a 0,953, frente a 0,879 de la version sin robustecer.

Su relevancia actual es acotada pero practica: no es un modelo de lenguaje ni un transformer, sino un clasificador ligero y sin dependencias pesadas (solo `numpy` y `huggingface_hub`), ejecutable en CPU, que se puede integrar en pipelines de seleccion de candidatos astronomicos. Es un ejemplo de modelo cientifico pequeno, reproducible y con limitaciones documentadas de forma explicita por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de arboles con boosting de gradiente (varias configuraciones promediadas) |
| Parametros totales | No disponible (modelo tabular basado en arboles; no se reporta numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada tabular de 9 caracteristicas: J, H, K, W1, W2, W3, W4, `w3_snr`, `w4_snr`) |
| Tipos de cuantizacion | No disponible (no aplica; no usa pesos en coma flotante de red neuronal) |
| Idiomas soportados | Ingles (documentacion y etiquetas) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el codigo |
| Formato de pesos | No disponible (carga mediante `snapshot_download` y el modulo `kamma_models.load`; el autor indica que no hay ficheros pickle) |

## Arquitectura y entrenamiento

KammaDisk es un clasificador tabular basado en ensembles de arboles con boosting de gradiente. El modelo publicado es el promedio de varios ensembles entrenados de forma distinta, incluyendo variantes entrenadas sobre copias con entradas faltantes y con ruido anadido, lo que busca estabilidad frente a observaciones incompletas o de menor calidad. El autor indica que las cifras de evaluacion provienen de validacion cruzada con todos los pasos de entrenamiento dentro de los pliegues, y que el fichero final se reentreno despues con todos los objetos.

Los datos de entrenamiento son 498 estrellas jovenes con disco del catalogo Herbig-Bell (Herbig & Bell 1988, via HEASARC) como clase positiva y 16.194 fuentes vecinas como clase negativa, con magnitudes de 2MASS y AllWISE. El preprocesado descarta los valores W3 y W4 cuando su relacion senal-ruido es inferior a 3. No se menciona uso de RLHF ni DPO, ni datos de entrenamiento en tokens al tratarse de datos tabulares.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad relativa de que una fuente sea una estrella joven con disco de polvo.
- Robustez a valores faltantes y a ruido: el promedio de ensembles entrenados con copias degradadas mantiene el AUC en 0,953 frente a 0,879 de la version simple.
- Gestion automatica de datos de baja calidad: ignora W3 y W4 cuando `w3_snr` o `w4_snr` estan por debajo de 3.
- Ejecucion en CPU sin dependencias pesadas: solo requiere `numpy` y `huggingface_hub`.
- Inferencia por lotes y por objeto individual mediante `m.predict([...])` con diccionarios de caracteristicas.
- Sin soporte de tool calling, agentes, vision, audio, generacion de texto ni razonamiento multi-paso: es un clasificador de una sola pasada.
- Funcionalidad monolingue: documentacion y etiquetas en ingles.

## Casos de uso

- Seleccion de candidatos a estrella joven en catalogos combinados 2MASS + AllWISE: se pasa a cada fuente sus magnitudes y relaciones senal-ruido y se ordena por la puntuacion del modelo para inspeccion visual o espectroscopica posterior. Es adecuado porque su AUC de 0,984 permite reducir drasticamente el numero de fuentes a revisar.
- Cruce con catalogos de regiones de formacion estelar: aplicar el modelo a fuentes alrededor de nubes moleculares conocidas para priorizar objetos con exceso infrarrojo en W3/W4, aprovechando que W3 y W4 son las bandas mas informativas para el exceso de disco.
- Filtrado de fuentes contaminantes en estudios de campo amplio: aplicar un umbral estricto (por ejemplo 1 % de falsos positivos) para descartar fuentes sin exceso infrarrojo antes de un analisis manual, con el 82 % de recuperacion reportado a ese nivel.
- Pipelines de calidad de datos fotometricos: usar el modelo como prueba de consistencia para detectar fuentes con magnitudes WISE anomalas o con relaciones senal-ruido incoherentes, gracias a su tolerancia a entradas faltantes.
- Prototipado y validacion metodologica: al ser ligero y ejecutable en CPU, sirve como linea base reproducible en estudios que comparen clasificadores de discos protoplanetarios o que necesiten un benchmark sencillo de machine learning tabular en astronomia.
- Integracion en servicios de consulta astronomica: cargar el modelo con `snapshot_download` y el modulo `kamma_models` en un servicio ligero que devuelva una puntuacion de "candidato a disco" para consultas fotometricas individuales, sin necesidad de GPU.
- Docencia y divulgacion: ejemplo de extremo a extremo de un clasificador cientifico con validacion cruzada por region del cielo y con limitaciones documentadas, util para ensenar buenas practicas de evaluacion en datos astronomicos.

## Benchmarks y rendimiento

| Metrica | KAMMA-STA-02 | Version simple del mismo modelo |
|---|---|---|
| AUC en validacion cruzada por region del cielo | 0,984 | No disponible |
| Recuperacion a 1 % de falsos positivos | 82 % | No disponible |
| Recuperacion a 5 % de falsos positivos | 93 % | No disponible |
| AUC con entradas parcialmente faltantes o mas ruidosas | 0,953 | 0,879 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un clasificador tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente.
- Cabe en GPU de consumo: no aplica, no necesita GPU.
- Opciones de despliegue: carga directa con `huggingface_hub.snapshot_download` y el modulo `kamma_models.load`, con dependencias `numpy` y `huggingface_hub`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un ensemble de arboles sobre 9 caracteristicas, el autor lo describe como ejecutable en CPU.
- Tamano del repositorio: 0,0 GB segun los metadatos de Hugging Face.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La unica referencia interna es la "version simple del mismo modelo", que obtiene un AUC de 0,879 frente a 0,953 de KAMMA-STA-02 en el escenario con entradas faltantes o ruidosas.

| Modelo | Tipo | Entradas | AUC (CV por region) | Licencia |
|---|---|---|---|---|
| KAMMA-STA-02 | Ensemble de arboles con boosting de gradiente | 9 caracteristicas fotometricas 2MASS/WISE | 0,984 | CC BY 4.0 (pesos) / MIT (codigo) |
| Version simple del mismo modelo | Ensemble de arboles con boosting de gradiente | Las mismas 9 caracteristicas | No disponible (0,879 con entradas degradadas) | CC BY 4.0 / MIT |
| Otros clasificadores de discos protoplanetarios | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Confusion con galaxias activas y gigantes polvorientas: el autor advierte que estos objetos pueden presentar excesos infrarrojos indistinguibles de un disco protoplanetario.
- Sesgo de brillo: la luminosidad es una caracteristica de entrada y las estrellas jovenes conocidas son mas brillantes que las fuentes de comparacion, lo que puede sesgar la puntuacion hacia objetos luminosos.
- La salida no es una probabilidad calibrada: el modelo ordena bien los objetos, pero el autor recomienda fijar el umbral sobre una muestra propia en lugar de interpretar la puntuacion como probabilidad.
- Dependencia de la calidad fotometrica: W3 y W4 se ignoran por debajo de SNR 3, y en escenarios con entradas faltantes o ruidosas el rendimiento cae (AUC 0,953 frente a 0,984).
- Clase positiva muy minoritaria en el entrenamiento (498 frente a 16.194 fuentes negativas), lo que afecta la calibracion y dificulta la generalizacion a poblaciones con otra proporcion de clases.
- Cobertura limitada a fuentes con fotometria 2MASS y AllWISE; no admite otras entradas ni espectros.
- Restricciones de licencia: los pesos y textos son CC BY 4.0, por lo que el uso comercial esta permitido con atribucion; el codigo es MIT. La atribucion recomendada por el autor es citar "KammaDisk v1.0 (KAMMA-STA-02) by KammaKamma".
- Modelo pequeno, con 0 descargas y 1 like en el momento de la ficha, y sin validacion independiente publicada; el autor indica que se creo con ayuda de IA (Claude).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene ventana de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaDisk
- Repositorio GitHub: https://github.com/KammaKamma/kamma-models
- Herbig-Bell Catalog via HEASARC: https://heasarc.gsfc.nasa.gov/
- 2MASS (University of Massachusetts, IPAC/Caltech, NASA, NSF): sin enlace explicito en la informacion disponible
- AllWISE (NASA/JPL-Caltech/UCLA): sin enlace explicito en la informacion disponible
