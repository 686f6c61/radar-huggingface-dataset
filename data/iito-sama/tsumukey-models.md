# iito-sama/tsumukey-models

## Resumen

TsumuKey models es un repositorio de artefactos de inferencia para TsumuKey, un teclado predictivo para iOS. No se trata de un unico modelo entrenado de forma generalista, sino de un paquete de dos componentes complementarios: un ranker compacto propio (en formato propietario `.rank`) para autocorreccion y prediccion de la siguiente palabra, y una version modificada de Gemma 3 270M de Google, con vocabulario recortado a cuatro idiomas y cuantizada a Q4_0 en formato GGUF. El autor es iito-sama y el repositorio se publica bajo una licencia mixta que combina la licencia propia del ranker con los terminos de uso de Gemma para el componente derivado.

El problema que resuelve es el de la prediccion de texto en tiempo real en un dispositivo movil con recursos limitados: el ranker puntua como encaja una palabra tras el contexto previo usando n-gramas de caracteres hasheados y un transformer de 2 capas que lee las ultimas 8 palabras, mientras que Gemma 270M actua como generador de sugerencias de siguiente palabra. La relevancia actual radica en que demuestra una estrategia de despliegue hibrida: un modelo pequeno especializado para la tarea de ranking y un modelo generativo recortado para complementar, ambos descargados bajo demanda por la app y verificados por checksum SHA-256.

El dato de parametros totales reportado en safetensors (141.286.016) no coincide con el tamano del componente Gemma 270M ni con el ranker descrito en la model card; se trata del recuento registrado en el repositorio y se reproduce tal cual, sin que la informacion disponible permita atribuirlo a un artefacto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ranker: transformer de 2 capas sobre n-gramas de caracteres hasheados (sin vocabulario). Generador: Gemma 3 270M modificado |
| Parametros totales | 141.286.016 (dato del repositorio en safetensors); Gemma 270M y ranker de 4,5 MB como artefactos independientes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ranker: ultimas 8 palabras. Gemma 270M: no disponible |
| Tipos de cuantizacion | Q4_0 (Gemma); ranker en formato propietario TKR4/TKR3 |
| Idiomas soportados | en, fr, de, es, it, pt (segun model card); tags de Hugging Face: en, fr, de, es |
| Licencia | Mixta: ranker bajo licencia propia del autor; Gemma bajo Gemma Terms of Use y Prohibited Use Policy |
| Formato de pesos | GGUF (Gemma), `.rank` (ranker), `models.json` con tamanos y checksums SHA-256 |

## Arquitectura y entrenamiento

El ranker es un modelo de puntuacion de palabras: recibe el texto previo y una palabra candidata, y devuelve una puntuacion de adecuacion. Las palabras se representan como n-gramas de caracteres hasheados, sin vocabulario cerrado, lo que permite generalizar a palabras no vistas y mantener el modelo en 4,5 MB. Sobre esa representacion opera un transformer de 2 capas que atiende a las ultimas 8 palabras del contexto. El entrenamiento se realizo sobre escritura simulada con ruido a partir de frases de Tatoeba y Wikipedia, lo que introduce errores tipograficos realistas para la tarea de autocorreccion. La version v11 amplia la cobertura a italiano y portugues y usa el formato TKR4 (build 101 y posteriores de la app); la v10 usa TKR3 y cubre los cuatro idiomas originales.

El segundo componente es Gemma 3 270M de Google, al que se le ha recortado el vocabulario a ingles, frances, aleman y espanol y se ha cuantizado a Q4_0, resultando en un archivo GGUF de 102 MB. No se documentan en la informacion disponible detalles sobre el proceso de recorte de vocabulario, el numero de tokens de entrenamiento adicional ni si hubo ajuste fino posterior. La innovacion destacable es la estrategia de despliegue: descarga bajo demanda, verificacion de integridad por SHA-256 y separacion entre un modelo de ranking ultraligero y un generador pequeno para sugerencias.

## Capacidades

- Autocorreccion: puntua palabras candidatas segun el contexto previo y selecciona la mas probable.
- Prediccion de siguiente palabra: genera sugerencias top-3, con un 29,4% de acierto en el conjunto de prueba de Mac para v10.
- Multilingue: ingles, frances, aleman, espanol, italiano y portugues en v11; los cuatro primeros en v10.
- Tolerancia a errores tipograficos: entrenado con escritura simulada ruidosa, por lo que maneja entradas con erratas.
- Generacion de texto limitada: el componente Gemma 270M puede producir texto, pero su uso previsto en este repositorio es la sugerencia de siguiente palabra.
- Integracion en app movil: formato disenado para descarga bajo demanda y verificacion de checksum en iOS.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Autocorreccion en teclados iOS: el ranker puntua cada candidato tras el contexto y elige la correccion mas probable; su tamano de 4,5 MB y su latencia reducida lo hacen adecuado para ejecucion local en el dispositivo.
- Prediccion de siguiente palabra en tiempo real: el ranker genera las tres sugerencias principales con un 29,4% de acierto en el conjunto de prueba, suficiente para una barra de sugerencias en el teclado.
- Soporte multilingue en un mismo teclado: la v11 cubre seis idiomas con un unico artefacto, lo que simplifica la gestion de idiomas en la app frente a un modelo por idioma.
- Manejo de escritura rapida con erratas: al entrenarse con ruido tipografico simulado, el ranker mantiene un 87,1% de palabras correctas con escritura rapida en los cuatro idiomas originales, lo que reduce correcciones erroneas en uso real.
- Sugerencias generativas complementarias: el Gemma 270M recortado puede emplearse para generar sugerencias cuando el ranker no alcanza confianza suficiente, a costa de 102 MB adicionales descargados bajo demanda.
- Verificacion de integridad en despliegue: el `models.json` con checksums SHA-256 permite a la app validar cada archivo antes de cargarlo, un patron reutilizable en pipelines de distribucion de modelos a clientes.
- Investigacion sobre modelos ultraligeros: el enfoque de n-gramas hasheados sin vocabulario y transformer de 2 capas sirve como referencia para tareas de ranking con presupuesto de memoria minimo.

## Benchmarks y rendimiento

| Metrica | v11 | v10 | Gemma 270M (referencia) |
|---|---|---|---|
| Palabras correctas, escritura cuidadosa (en/fr/de/es) | 95,5% | 95,7% | no disponible |
| Palabras correctas, escritura rapida (en/fr/de/es) | 87,1% | 87,2% | no disponible |
| Palabras correctas, escritura cuidadosa (it/pt) | 93,9% | no aplica | no disponible |
| Palabras correctas, escritura rapida (it/pt) | 84,9% | no aplica | no disponible |
| Top-3 siguiente palabra | no disponible | 29,4% | 30,2% |
| Top-3 siguiente palabra, solo ingles | no disponible | 35,4% | no disponible |

Los resultados de v10 corresponden a un conjunto de prueba de Mac de 12.351 palabras. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Ranker: 4,5 MB por archivo; cabe holgadamente en cualquier dispositivo iOS moderno y en CPU sin GPU.
- Gemma 270M Q4_0: 102 MB de pesos; la VRAM necesaria para inferencia completa no esta documentada, pero por tamano es apto para GPUs de consumo con 2-4 GB de memoria libre.
- GPU recomendadas: no disponibles; el caso de uso previsto es ejecucion en dispositivo movil, no en servidores.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 2 GB de VRAM para el componente Gemma cuantizado.
- Opciones de despliegue: llama.cpp u Ollama para el GGUF de Gemma; el ranker requiere el runtime propio de TsumuKey (formato `.rank`, no compatible con frameworks estandar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| TsumuKey ranker v11 | ~4,5 MB | 8 palabras | Ranking de palabras con n-gramas hasheados | Propietaria del autor |
| TsumuKey Gemma 270M Q4_0 | 270M | no disponible | Generacion de texto recortada a 4 idiomas | Gemma Terms of Use |
| Gemma 3 270M original | 270M | no disponible | Generacion de texto multilingue | Gemma Terms of Use |

No se dispone de datos de benchmarks comparativos con otros rankers de teclado en la informacion proporcionada. La unica comparacion publicada es interna: el ranker v10 alcanza un 29,4% en top-3 de siguiente palabra frente al 30,2% de Gemma 270M, con un tamano 22 veces menor.

## Limitaciones y advertencias

- El repositorio no contiene un modelo generalista: es un paquete de artefactos para una app concreta, y el ranker solo funciona con el runtime propietario de TsumuKey.
- El recuento de parametros en safetensors (141.286.016) no se corresponde con ninguno de los artefactos descritos en la model card; conviene verificar la procedencia antes de reutilizarlo.
- La licencia es mixta y el componente Gemma queda sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google, con restricciones para uso comercial y ciertos usos prohibidos.
- Los benchmarks publicados son internos, sobre conjuntos de prueba de Mac, y no comparables con evaluaciones estandar; no hay datos de MMLU, HumanEval ni GSM8K.
- El ranker solo atiende a las ultimas 8 palabras de contexto, por lo que no captura dependencias largas.
- Los tags de Hugging Face listan cuatro idiomas (en, fr, de, es) mientras que la model card declara seis; la cobertura real de italiano y portugues depende de la version del ranker (v11).
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El uso en produccion requiere gestionar la descarga bajo demanda y la verificacion SHA-256 de cada archivo antes de cargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iito-sama/tsumukey-models
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
