# alessiodicomo/punteggio-contatti-pmi

## Resumen

Punteggio contatti PMI es un paquete de dos modelos de scikit-learn publicados por el usuario alessiodicomo que estiman la probabilidad de que un contacto comercial de una pequena empresa se convierta en cliente. No es un modelo de lenguaje ni una red neuronal: se trata de clasificacion tabular clasica, con un arbol de decision de profundidad 4 (interpretable como reglas) y un HistGradientBoosting. El objetivo declarado es demostrar el metodo de lead scoring, no servir como modelo listo para produccion sobre datos reales.

El modelo es relevante como ejemplo didactico de pipeline completo: generacion de datos sinteticos con efectos conocidos, entrenamiento, evaluacion con AUC y serializacion mediante skops. Su ambito es muy acotado (idioma italiano, dominio de pymes, 4.000 contactos sinteticos) y su utilidad practica pasa por reentrenar con datos propios antes de cualquier uso real.

La ficha se elabora a partir de la model card y los metadatos de Hugging Face; no se dispone de informacion adicional sobre hiperparametros, composicion exacta del dataset ni validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision (profundidad 4) e HistGradientBoosting, ambos de scikit-learn |
| Parametros totales | no disponible (modelos tabulares; el arbol tiene profundidad 4, el boosting no reporta numero de iteraciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 10 variables) |
| Tipos de cuantizacion | no aplica; serializacion en formato skops |
| Idiomas soportados | italiano (categorias y documentacion en italiano) |
| Licencia | MIT |
| Formato de pesos | skops (`.skops`), cargable con `skops.io` |

## Arquitectura y entrenamiento

Se publican dos estimadores independientes de scikit-learn. El primero es un arbol de decision con profundidad maxima 4, pensado para ser leido como un conjunto de reglas (disponibles en `regole.md` del repositorio). El segundo es un HistGradientBoosting, un modelo de boosting sobre histogramas adecuado para datos tabulares de tamano medio. Ambos reciben 10 variables de entrada: seis numericas (`dipendenti`, `giorni_dal_primo_contatto`, `risposte_ricevute`, `ore_prima_risposta`, `pagine_viste`, `anni_attivita`) y cuatro categoricas o binarias (`settore`, `fonte`, `ha_sito`, `ha_chiesto_prezzo`).

El entrenamiento se realizo sobre 4.000 contactos sinteticos con efectos conocidos mas ruido, generados y documentados en el repositorio de GitHub del autor. No se reporta particion train/test, numero de iteraciones del boosting, criterio de impureza ni proceso de seleccion de hiperparametros. La serializacion con skops incluye un mecanismo de tipos de confianza que obliga a revisar los tipos antes de cargar el modelo.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de conversion de un contacto comercial.
- Salida de probabilidad via `predict_proba`, apta para priorizar listas de contactos.
- Modelo de arbol interpretable: las reglas de decision son auditables directamente.
- Modelo de boosting con mejor capacidad discriminativa en el quintil superior de la lista.
- Entrada mixta de variables numericas y categoricas/binarias.
- No soporta tool calling, agentes, generacion de texto, vision ni audio.
- No es multilingue: las categorias y la documentacion estan en italiano.

## Casos de uso

- Priorizacion de leads en una pyme: ordenar los contactos entrantes por probabilidad estimada de conversion para que el equipo comercial llame primero a los mas prometedores. El modelo de boosting concentra 2,56 veces la media de clientes en el 20 % mejor de la lista.
- Segmentacion de cartera comercial: usar las probabilidades como variable de scoring en un CRM para agrupar contactos en tramos de prioridad y asignar esfuerzo comercial de forma proporcional.
- Analisis de sensibilidad de variables: con el arbol de profundidad 4 se pueden explicar a un responsable comercial que factores (por ejemplo, haber pedido precio o responder rapido) empujan la probabilidad al alza.
- Prototipo de pipeline de lead scoring: servir de plantilla end-to-end (generacion de datos, entrenamiento, serializacion con skops, carga con Hugging Face Hub) para equipos que quieran montar su propio sistema.
- Docencia y formacion: ejemplo reproducible de clasificacion tabular con metricas AUC y ganancia en el decil o quintil superior, util en cursos de ciencia de datos aplicada a negocio.
- Evaluacion de metodologia antes de invertir en datos reales: validar el esquema de variables y el flujo de puntuacion en un entorno controlado antes de recopilar historicos propios.
- Integracion en un servicio interno: cargar el `.skops` en un endpoint Python y devolver la probabilidad por contacto, siempre tras reentrenar con datos de la empresa.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas internas sobre el conjunto sintetico:

| Modelo | AUC | Clientes en el 20 % mejor de la lista |
|---|---|---|
| Arbol de decision (profundidad 4) | 0,775 | 2,25× la media |
| HistGradientBoosting | 0,767 | 2,56× la media |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos de lead scoring de terceros.

## Requisitos de hardware

- VRAM estimada: no aplica; son modelos tabulares de scikit-learn que se ejecutan en CPU.
- GPU: no necesaria; el boosting sobre histogramas puede usar CPU sin problema con 4.000 filas de entrenamiento.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y los ficheros `.skops` son de tamano reducido.
- Despliegue: carga directa con `skops.io` en un script o servicio Python; tambien es posible exportar el arbol a reglas o a otros formatos. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles; por la naturaleza del modelo se espera inferencia en microsegundos o pocos milisegundos por fila en CPU, aunque no se ha medido ni publicado.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. Como referencia conceptual, dentro del propio paquete se comparan entre si el arbol de decision y el HistGradientBoosting:

| Modelo | Tipo | AUC | Ganancia en top 20 % | Licencia |
|---|---|---|---|---|
| Arbol de decision (profundidad 4) | Arbol interpretable | 0,775 | 2,25× | MIT |
| HistGradientBoosting | Boosting | 0,767 | 2,56× | MIT |

No hay comparacion con alternativas externas de lead scoring (por ejemplo, modelos de Gradient Boosting de otros autores o servicios comerciales) en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el propio autor advierte que no debe usarse para decidir sobre contactos reales sin reentrenamiento.
- AUC moderada (0,775 y 0,767): la discriminacion es limitada y no apta para decisiones automaticas de alto impacto.
- Ambito restringido al italiano y a variables definidas para pymes; las categorias de `settore` y `fonte` no estan documentadas en detalle en la model card.
- Riesgo de sobreajuste al generador sintetico: los efectos aprendidos reflejan el proceso de simulacion, no necesariamente el comportamiento real del mercado.
- Carga con skops: requiere revisar los tipos de confianza antes de deserializar; cargar modelos de terceros sin esa comprobacion es un riesgo de seguridad.
- Licencia MIT: permite uso comercial, pero no hay garantias ni soporte del autor.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- No se documentan sesgos, calibracion de probabilidades ni validacion cruzada; la probabilidad estimada debe tratarse como ordinal, no como probabilidad calibrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiodicomo/punteggio-contatti-pmi
- Repositorio de generacion de datos y explicacion: https://github.com/alessiodicomo/previsioni-pmi
- Reglas del arbol: https://huggingface.co/alessiodicomo/punteggio-contatti-pmi/blob/main/regole.md
