# mvdelibas/tr-rota-tercih-minilm

## Resumen

TR-Rota-Tercih MiniLM head es un modelo de clasificación de texto en turco desarrollado por mvdelibas que convierte peticiones de ruta en lenguaje natural en una modalidad de transporte (a pie o en vehículo) y cinco pesos numéricos para un motor de enrutamiento. No se trata de un transformer completo entrenado desde cero, sino de un conjunto de cabezas lineales (regresión ridge) montadas sobre el codificador congelado `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, con un total de aproximadamente 63 KB de pesos en formato JSON.

El problema que resuelve es concreto: traducir frases como "Akşam yürüyeceğim, yokuş ve merdiven olmasın, ana caddeden uzak dursun" ("Voy a caminar por la tarde, sin cuestas ni escaleras, lejos de la avenida principal") en parámetros que un router GIS pueda consumir directamente: modo a pie, peso de pendiente 0,71, evitación de vías principales 1,0, evitación de escaleras 0,65, preferencia por calles iluminadas 0,67 y evitación de superficies sin pavimentar 0,3. Es relevante para aplicaciones de navegación accesible y planificación de rutas donde el usuario expresa restricciones en lenguaje libre y se necesita una interpretación estructurada.

La arquitectura es deliberadamente ligera: el encoder multilingüe permanece congelado y solo se entrenan cabezas lineales sobre las embeddings de cláusula, lo que permite ejecución en navegador mediante transformers.js con cuantización q8 y garantiza que la petición del usuario nunca abandone su dispositivo. El modelo está entrenado exclusivamente con datos sintéticos y declara una precisión media de 0,827 sobre el split de test del dataset TR-Rota-Tercih.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (ridge) sobre encoder congelado MiniLM-L12-v2 (transformer) |
| Parametros totales | 63 KB de pesos en JSON (cabezas); encoder base MiniLM-L12-v2 no disponible en la informacion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder base MiniLM-L12-v2 soporta 128 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | q8 para el encoder en transformers.js; cabezas en JSON sin cuantizar |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | JSON (`tercih_parca.json`) con cabezas `soz`, `deger`, `kip_soz`, `kip_arac`, umbrales y valores por defecto; encoder base en safetensors via sentence-transformers |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. Primero segmenta la frase de entrada en cláusulas usando comas, puntos, dos puntos, signos de interrogación y las conjunciones " ve ", " ama " y " fakat ". Cada cláusula se embebe con mean pooling y normalización L2 mediante el encoder congelado `paraphrase-multilingual-MiniLM-L12-v2`. Después, para cada una de las cinco preferencias (iluminación, evitar vías principales, evitar escaleras, evitar pendientes, evitar sin pavimentar) hay dos cabezas lineales: una que puntúa si la cláusula habla de esa preferencia (`soz`, 384×5) y otra que predice su valor (`deger`, 384×5). La cláusula con mayor puntuación gana si supera el umbral 0,4; en caso contrario se mantiene el valor por defecto del modo. Otras dos cabezas (`kip_soz`, `kip_arac`, de dimensión 384) deciden la modalidad: qué cláusula menciona un modo y si esa cláusula implica conducción.

El entrenamiento se realizó exclusivamente sobre frases sintéticas generadas a partir de una lista manual de expresiones, con el dataset `mvdelibas/tr-rota-tercih`. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO, algo esperable dado que las cabezas son regresiones ridge. La innovación técnica principal es la trazabilidad: la salida indica de qué cláusula proviene cada decisión, lo que permite mostrar al usuario por qué se movió un control y corregirlo. El umbral 0,4 se eligió entre tres valores (0,3, 0,4, 0,5) sobre el mismo split de test, por lo que la métrica agregada está ligeramente optimista.

## Capacidades

- Clasificación de modalidad de transporte en turco: distingue entre ir a pie y conducción.
- Extracción de cinco preferencias de ruta con valor continuo: iluminación de calles, evitación de vías principales, evitación de escaleras, evitación de pendientes y evitación de superficies sin pavimentar.
- Segmentación de la petición en cláusulas y atribución de cada decisión a la cláusula concreta que la motivó.
- Inferencia en navegador con transformers.js (cuantización q8), sin envío de datos al servidor.
- Inferencia en Python mediante `tahmin.py` con sentence-transformers y numpy.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No dispone de modo thinking, visión ni audio.
- Capacidad monolingüe: solo turco.

## Casos de uso

- Navegación accesible en aplicaciones móviles: el modelo interpreta restricciones expresadas en lenguaje libre ("sin escaleras", "sin cuestas") y las convierte en pesos para el router, mostrando al usuario qué se entendió y permitiéndole ajustar los controles antes de calcular la ruta.
- Planificación de rutas peatonales nocturnas: la preferencia por calles iluminadas (peso extraído de frases como "akşam" o "aydınlık") permite que el router priorice vías con alumbrado cuando el usuario lo solicita implícitamente.
- Integración en paneles GIS de escritorio: el archivo JSON de 63 KB se carga en un script Python y alimenta un motor de enrutamiento existente sin necesidad de infraestructura de inferencia GPU.
- Aplicaciones web de senderismo o ciclismo urbano: la evitación de superficies sin pavimentar y de pendientes se traduce en pesos que ajustan el coste de las aristas del grafo de rutas.
- Asistentes de voz para conducción: la cabeza `kip_arac` decide si la petición implica conducción, lo que permite cambiar el perfil de enrutamiento (por ejemplo, evitar vías peatonales) de forma automática.
- Demostradores educativos de PLN en turco: el modelo sirve como ejemplo de extracción de parámetros estructurados a partir de lenguaje natural con un coste computacional mínimo y ejecución íntegra en cliente.
- Filtrado previo en sistemas de atención al usuario de transporte: clasifica peticiones entrantes según preferencias para enrutarlas al formulario o al agente adecuado.

## Benchmarks y rendimiento

Resultados medidos sobre el split de test del dataset `mvdelibas/tr-rota-tercih` (1.000 frases no vistas en entrenamiento):

| Tarea | Precision (lado de 0,5) | Error absoluto medio |
|---|---|---|
| Modo (a pie / conducir) | 0,893 | no disponible |
| Calles iluminadas | 0,943 | 0,093 |
| Evitar vías principales | 0,898 | 0,141 |
| Evitar escaleras | 0,805 | 0,185 |
| Evitar pendientes | 0,718 | 0,215 |
| Evitar sin pavimentar | 0,706 | 0,205 |
| Media de las seis | 0,827 | no disponible |

Referencias comparativas internas aportadas por el autor: un modelo de n-gramas de caracteres sobre un split anterior obtenía aproximadamente 0,75 de media; una única embedding para toda la frase daba resultados mixtos; las cabezas a nivel de cláusula con umbral 0,5 alcanzaban 0,816 en el split actual; y una cabeza de vecino más cercano sobre cláusulas de entrenamiento puntuaba entre 0,76 y 0,79.

## Requisitos de hardware

- VRAM para inferencia: mínima; el encoder MiniLM-L12-v2 en q8 ocupa del orden de decenas de MB y las cabezas lineales 63 KB en JSON.
- GPU recomendadas: no requiere GPU; funciona en CPU y en navegador. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobredimensionada para esta carga.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles mediante transformers.js.
- Opciones de despliegue: transformers.js en navegador (con `dtype: "q8"`), sentence-transformers en Python, y cualquier runtime que cargue el encoder base más las operaciones lineales en numpy.
- Latencia y throughput: no disponibles en la informacion; por el tamaño del encoder y la naturaleza lineal de las cabezas, se espera latencia de milisegundos en CPU para frases cortas, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TR-Rota-Tercih MiniLM head | 63 KB de cabezas sobre MiniLM-L12-v2 | no disponible | Extracción de preferencias de ruta en turco | apache-2.0 | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | no disponible en la informacion | no disponible | Embeddings multilingües genéricos | apache-2.0 | Hugging Face |
| Modelo de n-gramas de caracteres (referencia del autor) | no aplica | no aplica | Clasificación por n-gramas | no disponible | no disponible |
| Cabeza de vecino más cercano sobre cláusulas (referencia del autor) | no aplica | no aplica | Clasificación por similitud | no disponible | no disponible |

No se dispone de comparación con otros modelos públicos de extracción de preferencias de ruta en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con frases sintéticas generadas a partir de una lista manual de expresiones; las peticiones reales contendrán palabras nunca vistas.
- Fallos conocidos documentados por el autor: "koltuk değneğiyle hastaneye gidiyorum" (con muletas) se clasifica como conducción sin preferencias; "bavulla" (con maleta) no se asocia a escaleras; "basamak olmasın" (sin escalones, frase solo de test) no se detecta mientras que "merdiven olmasın" sí.
- Pendientes y superficies sin pavimentar son las salidas más débiles (precisión 0,718 y 0,706 respectivamente).
- El autor advierte explícitamente de que no debe usarse para enrutamiento de accesibilidad donde un error pueda llevar a un usuario de silla de ruedas a subir escaleras; en esos casos la restricción debe fijarse manualmente.
- El umbral 0,4 se seleccionó sobre el mismo split de test, por lo que la métrica de 0,827 está ligeramente inflada.
- Modelo monolingüe en turco; no procesa peticiones en otros idiomas.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base MiniLM-L12-v2 debe verificarse por separado.
- Debe mostrarse siempre al usuario el resultado del parseo y permitir su corrección antes de aplicar la ruta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/tr-rota-tercih-minilm
- Dataset: https://huggingface.co/datasets/mvdelibas/tr-rota-tercih
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- transformers.js: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
