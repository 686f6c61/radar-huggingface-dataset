# kammakamma/KammaBiosphere

## Resumen

KammaBiosphere (identificador interno `KAMMA-BIO-01`) es un clasificador de espectros de transmision planetary desarrollado por el usuario kammakamma. Su proposito es distinguir, a partir de un espectro unidimensional entre 0,6 y 12 micrometros, entre siete clases que incluyen planetas sin actividad biologica, atmosferas con mezclas de gases compatibles con vida y trazas que simulan actividad industrial.

Tecnicamente es una red convolucional unidimensional muy pequena, de aproximadamente 289.000 pesos, distribuida en formato safetensors y pensada para ejecutarse en CPU sin dependencias pesadas. Se entrena exclusivamente sobre espectros simulados por el propio autor, con bandas de absorcion simplificadas, por lo que debe entenderse como una prueba de concepto metodologica y no como una herramienta lista para analizar observaciones reales.

Su relevancia actual es limitada pero ilustrativa: ocupa el nicho de modelos cientificos ligeros y reproducibles aplicados a la caracterizacion de exoplanetas, un area donde los datos reales de espectroscopia de transmision de calidad siguen siendo escasos. El modelo declara explicitamente que no ha sido validado con espectros reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional unidimensional (1D CNN) |
| Parametros totales | 289.000 pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de longitud variable: espectro 0,6-12 µm) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; ejecucion en CPU) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el codigo |
| Formato de pesos | safetensors (carga mediante `kamma_models.load`, sin ficheros pickle) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional unidimensional disenada para procesar una secuencia espectral de tres canales por posicion: longitud de onda, profundidad de transito y error asociado, expresados en la misma unidad. El modelo devuelve una distribucion sobre siete clases, entre las que se incluyen categorias de planeta muerto, espectros con gases compatibles con vida y senales de actividad tecnologica.

El entrenamiento se realizo unicamente con espectros simulados generados por el autor, con bandas de absorcion simplificadas en el rango de 0,6 a 12 µm. No se emplearon datos externos de observaciones reales ni se documenta el uso de RLHF, DPO u otras tecnicas de alineacion, algo esperable en un clasificador supervisado de este tipo. La model card indica que el desarrollo conto con asistencia de IA (Claude).

## Capacidades

- Clasificacion de espectros de transmision planetaria en siete categorias.
- Deteccion de mezclas de gases compatibles con vida (biosignaturas simuladas).
- Deteccion de trazas asociadas a actividad industrial simulada.
- Discriminacion entre planetas sin actividad y planetas con senales de interes.
- Inferencia sobre CPU con dependencias minimas (numpy, torch, safetensors, huggingface_hub).
- Procesamiento de espectros de longitud variable dentro del rango 0,6-12 µm.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Prototipado de pipelines de analisis espectroscopico: el modelo puede integrarse como primer clasificador en una cadena de procesamiento de datos simulados para validar formatos de entrada (longitud de onda, profundidad, error) antes de conectar modelos mas complejos.
- Generacion de datos de entrenamiento sinteticos: servir como referencia rapida para comprobar la coherencia de simulaciones propias de espectros antes de distribuirlas a un modelo mayor.
- Docencia y divulgacion en astrobiologia: introducir de forma practica como se traduce un espectro de transmision en una clasificacion de habitabilidad simulada, con un modelo de apenas 289.000 pesos ejecutable en portatil.
- Estudios de sensibilidad al ruido: evaluar como degrada la precision del clasificador (51 %% a S/N 1, 98 %% a S/N 10) al reducir la relacion senal-ruido, util para planificar requisitos de observacion de futuros telescopios.
- Analisis de falsos positivos en deteccion de biosignaturas: usar los umbrales de falsa alarma del 1 %% (10 %% a S/N 1, 95 %% a S/N 5) para calibrar criterios de cribado en estudios conceptuales.
- Evaluacion de conjunto de espectros anonimizados con fines comparativos: el modelo es determinista y sin estado, adecuado para correr como script reproductible en entornos de investigacion con licencia CC BY 4.0.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre espectros simulados:

| Metrica | S/N 1 | S/N 2 | S/N 3 | S/N 5 | S/N 10 |
|---|---|---|---|---|---|
| Precision en 7 clases | 51 %% | 76 %% | 86 %% | 93 %% | 98 %% |
| Deteccion de biosignaturas al 1 %% de falsas alarmas | 10 %% | no disponible | 75 %% | 95 %% | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible con respecto a conjuntos externos (por ejemplo, MMLU, HumanEval o GSM8K, categorias que no aplican a este modelo). Los datos anteriores son mediciones internas sobre simulacion propia y no han sido contrastados con espectros reales.

## Requisitos de hardware

- VRAM estimada: practicamente nula en GPU; el modelo tiene 289.000 pesos (del orden de 1-2 MB en puntos flotantes de 32 bits) y corre en CPU.
- GPU recomendadas: ninguna especifica; funciona en cualquier CPU moderna y en cualquier GPU consumer (RTX 3060, RTX 4090, lleptops integrados) si se desea.
- Cabe en cualquier GPU consumer: si.
- Opciones de despliegue: script Python propio mediante `huggingface_hub.snapshot_download` + `kamma_models.load`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; por el tamano del modelo se espera del orden de milisegundos por espectro en CPU, pero no se ha publicado medicion.

## Comparativa con modelos similares

No hay modelos publicos comparables documentados en la informacion proporcionada. El autor distribuye otros modelos propios en el mismo repositorio de GitHub (`KammaKamma/kamma-models`), pero no se especifica su nombre ni sus cifras.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaBiosphere (KAMMA-BIO-01) | 289.000 | espectro 0,6-12 µm | 98 %% a S/N 10 (simulacion) | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento exclusivamente sobre simulacion: no ha sido probado con espectros reales.
- Las bandas de absorcion sinteticas estan fuertemente simplificadas frente a espectros fisicos.
- No existe todavia ningun planeta en zona habitable con un espectro de esta calidad, segun la propia model card.
- Un resultado "compatible con vida" solo indica que la mezcla de gases se parece a la simulada; no constituye evidencia de vida.
- Riesgo de alucinacion: como clasificador no genera texto, pero puede asignar clases de forma erratica con senales de baja calidad (51 %% de acierto a S/N 1).
- Sesgos desconocidos: al depender del generador sintetico del autor, el modelo hereda los sesgos y simplificaciones de esa simulacion.
- Repositorio con 0 descargas y 0 likes, tamano 0.0 GB (en el momento de la consulta), sin pipeline de Hugging Face declarado.
- Licencia CC BY 4.0 para pesos y textos y MIT para el codigo: uso comercial permitido con atribucion; el autor solicita citar la fuente.
- Aplicabilidad limitada a trabajos academicos o demostrativos; no recomendado en produccion para analisis real de datos astronomicos.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaBiosphere
- Repositorio GitHub: https://github.com/KammaKamma/kamma-models
- Paper, blog o demo adicionales: no disponible
