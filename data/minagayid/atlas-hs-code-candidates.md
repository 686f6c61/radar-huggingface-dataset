# minagayid/atlas-hs-code-candidates

## Resumen

Atlas HS code candidates es un clasificador de texto cerrado que, dada una descripcion de producto, propone las partidas arancelarias HS de 4 digitos mas probables. Lo desarrolla el usuario de Hugging Face minagayid como componente del buscador Customs Compass (atlasworkbench.pages.dev), cuyo campo de busqueda acepta un codigo, un enlace de producto o una descripcion en palabras. El problema que aborda es concreto: que un importador pueda localizar la linea arancelaria adecuada sin conocer de antemano el codigo.

Tecnicamente no es una red neuronal profunda, sino un pipeline clasico de TF-IDF (palabras de 1-2 y caracteres de 3-5) seguido de un LinearSVC, empaquetado en un artefacto joblib de unos 0,2 GB. Se entrena sobre 31.255 filas deduplicadas procedentes de cuatro aranceles publicados (Egipto, US HTS 2026 Rev 24, Australian Working Tariff y EU CN 2026), que cubren 1.263 partidas HS4 distintas en ingles y arabe.

Su relevancia es practica y metodologica: el autor documenta de forma explicita que el modelo es un generador de candidatos y no un dictamen clasificatorio, y publica resultados honestos que muestran que, con cabeceras nunca vistas, el top-1 cae a cero por construccion. Es un ejemplo util de evaluacion realista en clasificacion cerrada con muchas clases y datos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico TF-IDF (palabras 1-2 + caracteres 3-5) + LinearSVC (modelo cerrado de clasificacion multiclase) |
| Parametros totales | No disponible (no es un modelo neuronal; el repo ocupa 0,2 GB en formato joblib) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (vectorizacion TF-IDF sobre la descripcion completa del producto) |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | Ingles y arabe (en, ar) |
| Licencia | CC0 1.0 (dominio publico) |
| Formato de pesos | joblib (`hs_baseline.joblib`); incluye vectorizadores TF-IDF, SVM lineal y lista de etiquetas; acompanado de `training_rows.csv` y `model_meta.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal multiclase sobre caracteristicas TF-IDF, con dos espacios de rasgos combinados: n-gramas de palabras de 1 a 2 y n-gramas de caracteres de 3 a 5. La salida es un ranking de partidas HS de 4 digitos (1.263 clases distintas). El entrenamiento se hizo sobre las descripciones hoja de cada linea arancelaria de cuatro fuentes: arancel de la Egyptian Customs Authority (8.867 descripciones deduplicadas de 19.303 filas de tipos), US HTS 2026 Rev 24, Australian Working Tariff y EU Combined Nomenclature 2026 (22.388 filas en conjunto para las tres en ingles). En total, 31.255 filas deduplicadas. Para el arancel estadounidense se uso el ultimo segmento de la jerarquia impresa como texto.

El autor evalua dos particiones: una aleatoria (10 % de lineas, de modo que la misma partida aparece en entrenamiento y test) y otra por cabecera no vista (10 % de las partidas retiradas por completo). Como contraste entreno distilbert-base-multilingual-cased durante 2 epocas sobre el mismo conjunto en+ar, y tambien una linea base de mayoria por capitulo. No hay RLHF, DPO ni ajuste por preferencias: es un pipeline supervisado convencional. La innovacion relevante no es tecnica sino de evaluacion: separar explicitamente el rendimiento en cabeceras vistas del rendimiento en cabeceras no vistas y publicar el segundo, que es el que importa en produccion.

## Capacidades

- Clasificacion de texto cerrada sobre 1.263 partidas HS4, con salida en forma de ranking top-1, top-3 y top-5.
- Prediccion auxiliar de capitulo arancelario (2 digitos), util para acotar la busqueda.
- Generacion de candidatos para un consumidor humano que confirma la linea, no clasificacion autonoma.
- Multilingue limitado a ingles y arabe.
- No soporta tool calling ni function calling.
- No soporta agentes, razonamiento multi-paso ni modo de pensamiento.
- No procesa imagenes, audio ni enlaces de producto.
- No realiza calculos arancelarios ni estimaciones de derechos.

## Casos de uso

- Busqueda de linea arancelaria en una interfaz de importador: dado el texto de una descripcion, el modelo devuelve cinco partidas HS4 candidatas que el usuario revisa y confirma, reduciendo el espacio de busqueda frente a recorrer el arancel completo.
- Recuperacion lexica con respaldo del modelo: usar primero recuperacion por coincidencia de palabras sobre el arancel publicado (instantanea y offline) y recurrir al clasificador solo cuando la busqueda lexica no devuelva nada, mostrando entonces el top-5 como sugerencias.
- Acotado de capitulo para formularios aduaneros: la prediccion de capitulo (top-1 de 0,666 en ingles y 0,892 en arabe en la particion aleatoria) puede preseleccionar el capitulo en un desplegable antes de que el usuario elija la partida.
- Normalizacion de catalogos de producto: en un sistema de gestion de inventario o ERP con descripciones de producto heredadas, el modelo puede asignar partidas HS4 provisionales para revision posterior por un especialista.
- Soporte a equipos de comercio internacional en consultas rutinarias: para descripciones que reproducen la redaccion del arancel, el modelo ofrece candidatos fiables con top-1 de 0,794 en arabe y 0,578 en en+ar (particion aleatoria).
- Clasificacion previa en pipelines de facturacion o documentacion aduanera: como primer paso de un flujo donde un humano valida cada sugerencia, nunca como unica fuente de la declaracion.
- Evaluacion comparativa de enfoques: como referencia publica y reproducible (con notebooks en Kaggle) para quien quiera medir cuanto aporta un transformer frente a un modelo lineal en un dominio de arancel con pocas filas por clase.

## Benchmarks y rendimiento

| Modelo | Conjunto | Particion | top-1 | top-3 | top-5 | capitulo (2 digitos) top-1 |
|---|---|---|---|---|---|---|
| TF-IDF + LinearSVC | en | aleatoria | 0,483 | 0,617 | 0,655 | 0,666 |
| TF-IDF + LinearSVC | en | cabecera no vista | 0,000 | 0,000 | 0,000 | 0,421 |
| TF-IDF + LinearSVC | ar | aleatoria | 0,794 | 0,875 | 0,895 | 0,892 |
| TF-IDF + LinearSVC | ar | cabecera no vista | 0,000 | 0,000 | 0,000 | 0,557 |
| TF-IDF + LinearSVC | en+ar | aleatoria | 0,578 | 0,693 | 0,724 | 0,732 |
| distilbert-base-multilingual-cased, 2 epocas | en+ar | aleatoria | 0,132 | 0,178 | 0,215 | 0,238 |
| distilbert-base-multilingual-cased, 2 epocas | en+ar | cabecera no vista | 0,078 | 0,164 | 0,189 | 0,204 |
| Linea base mayoria por capitulo | en | aleatoria | 0,107 | - | - | - |
| Linea base mayoria por capitulo | ar | aleatoria | 0,080 | - | - | - |

Prueba fuera de distribucion con frases de comprador (top-5 de partidas):

| Consulta | top-5 partidas HS |
|---|---|
| mobile phone | 8705, 9406, 8517, 8479, 9205 |
| silicone phone case | 3910, 3214, 8517, 9202, 9102 |
| frozen beef carcass | 1602, 0307, 1601, 0204, 0308 |

## Requisitos de hardware

- Inferencia en CPU suficiente: al ser un pipeline TF-IDF + LinearSVC, no requiere GPU ni VRAM dedicada. La memoria en RAM depende del tamano del vocabulario y del artefacto joblib (el repo completo ocupa 0,2 GB).
- No aplica el concepto de cuantizacion ni de VRAM estimada por precision (FP16, INT8, 4 bits): no hay pesos neuronales.
- Cabe en cualquier maquina consumer, incluidos portatiles modestos y entornos sin GPU.
- Opciones de despliegue: carga directa con joblib y scikit-learn en Python, inclusion en un microservicio, o llamada desde el propio flujo de la aplicacion web Customs Compass. No hay adaptadores para vLLM, llama.cpp, Ollama ni TGI porque el formato no es safetensors ni GGUF.
- Latencia y throughput: no se han publicado medidas numericas explicitas. El autor indica que la recuperacion lexica sobre el arancel es instantanea y offline, y reserva el modelo como respaldo.
- El entrenamiento publicado se ejecuto en GPU gratuita de Kaggle, lo que da una referencia de coste muy bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas HS code candidates (TF-IDF + LinearSVC) | No aplica (modelo lineal sobre TF-IDF) | No aplica | top-1 0,578 en+ar (aleatoria); 0,000 en cabecera no vista | CC0 1.0 | Hugging Face, repo con metodo, numeros y limites; pesos joblib indicados como pendientes de subida |
| distilbert-base-multilingual-cased (ajustado 2 epocas) | ~135 M | 512 tokens | top-1 0,132 en+ar (aleatoria); 0,078 en cabecera no vista | Apache 2.0 (modelo base) | Hugging Face; el ajuste concreto esta en notebooks del autor en Kaggle |
| Otros clasificadores de codigos arancelarios publicados | No disponible | No disponible | No disponible | No disponible | No disponible |
| LLM generativos aplicados a clasificacion arancelaria | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Una partida nunca vista puntua cero en top-1 por construccion: un clasificador de conjunto cerrado no puede nombrar una clase que no ha aprendido. Las unicas medidas honestas de generalizacion son las de capitulo en la particion de cabecera no vista (0,421 en ingles y 0,557 en arabe).
- Aprende la redaccion de los catalogadores. El texto de entrenamiento es la fraseologia del arancel, no como describe un comprador el producto; una frase de comprador queda fuera de distribucion, como muestran las pruebas con "mobile phone" o "silicone phone case".
- El arabe puntua muy por encima del ingles (0,794 frente a 0,483 en top-1) porque el arancel egipcio tiene menos formulaciones distintas por partida y el conjunto arabe es mas autosemejante; esto no implica que el arabe sea mas facil en el mundo real.
- Solo predice partidas HS4. Las lineas nacionales egipcias de 8 digitos no se predicen, por lo que la herramienta sigue necesitando el paso de confirmacion "es esta tu linea".
- No hace recuperacion de enlaces de producto, no procesa imagenes y no calcula derechos arancelarios.
- No debe cablearse como unica ruta de una frase a una linea: el propio autor recomienda recuperacion lexica primero y el modelo como respaldo, mostrando su top-5 como candidatos a elegir.
- Al ser un generador de candidatos, no constituye un dictamen clasificatorio ni una resolucion vinculante.
- No se han documentado sesgos especificos mas alla del sesgo de formulario derivado de entrenar con el texto de las tarifas publicadas.
- Riesgo de alucinacion: en el sentido convencional de un LLM no aplica, pero el riesgo equivalente es devolver una partida plausible y erronea en primer lugar, algo frecuente en las pruebas con descripciones de comprador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minagayid/atlas-hs-code-candidates
- Herramienta Customs Compass: https://atlasworkbench.pages.dev
- Notebook de reproduccion (Kaggle): https://www.kaggle.com/code/minagayid/atlas-hs-code-candidates-v2
- Notebook con presupuesto justo para el transformer (6 epocas, lr 1e-4): https://www.kaggle.com/code/minagayid/atlas-hs-transformer-fair-budget
- Modelo base del contraste: distilbert-base-multilingual-cased (Hugging Face)
