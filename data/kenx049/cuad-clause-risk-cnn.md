# KenX049/cuad-clause-risk-cnn

## Resumen

cuda-clause-risk-cnn es un clasificador multi-etiqueta de texto basado en TextCNN que detecta seis tipos de clausulas relevantes por riesgo en contratos comerciales: cap on liability, non-compete, license grant, audit rights, termination for convenience e insurance. Lo desarrolla KenX049 y esta fine-tuneado sobre CUAD v1 (The Atticus Project), un corpus de contratos comerciales estadounidenses etiquetados a nivel de clausula.

El modelo resuelve un problema acotado pero practico: localizar pasajes contractuales que un abogado deberia revisar, como utilidad de triaje y no como sustituto del analisis juridico. Su relevancia radica en que evita la necesidad de contexto largo mediante una estrategia de ventanas deslizantes de 300 palabras con solapamiento de 100, algo alineado con el hecho documentado de que el 97 % de los contratos de CUAD superan 512 tokens y el 70 % superan 4.096.

Al tratarse de una arquitectura TextCNN y no de un transformer, no dispone de carga estandar mediante `from_pretrained`; se utiliza a traves del repositorio de entrenamiento del autor o de una demo web. El modelo es de investigacion, con licencia MIT y solo idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TextCNN (red neuronal convolucional para texto), no transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 300 palabras con 100 palabras de solapamiento; no hay contexto largo nativo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un TextCNN clasificador multi-etiqueta con seis salidas sigmoideas independientes en lugar de softmax, porque un mismo contrato puede contener varias de estas clausulas simultaneamente. El texto se segmenta en ventanas solapadas de 300 palabras (100 de solapamiento); una ventana recibe una etiqueta si solapa de forma significativa con un span de clausula anotado en CUAD. La funcion de perdida es entropia cruzada binaria ponderada por la ratio negativo-positivo de cada etiqueta, que oscila entre 22x y 69x: el 85 % de las ventanas no lleva ninguna etiqueta, por lo que una perdida sin ponderar colapsa a predecir vacio.

El conjunto de entrenamiento abarca 368 contratos, con particiones asignadas por contrato completo y nunca por ventana, lo que evita fuga de informacion entre splits. Los umbrales de decision se ajustan por etiqueta sobre el split de validacion y se definen de forma distinta para ventana y para contrato; el umbral de contrato se obtiene combinando las ventanas con una agregacion noisy-or.

## Capacidades

- Clasificacion multi-etiqueta de clausulas contractuales en seis categorias de riesgo: Cap on Liability, Non-Compete, License Grant, Audit Rights, Termination for Convenience e Insurance.
- Prediccion a nivel de ventana (pasaje concreto) y a nivel de documento completo mediante agregacion de ventanas con noisy-or.
- Salidas con puntuaciones por etiqueta y predicciones binarias tras aplicar umbrales calibrados.
- No dispone de generacion de texto, razonamiento libre, codigo ni matematicas: es exclusivamente un clasificador.
- No soporta tool calling, function calling ni comportamiento de agente.
- No tiene capacidades multilingues: solo ingles.
- No incluye vision, audio ni modo de razonamiento.
- Ejecucion en navegador disponible mediante demo web, sin instalacion.

## Casos de uso

- Triaje legal previo a revision: el clasificador marca en segundos que contratos contienen clausulas de responsabilidad, no competencia o seguro, permitiendo priorizar la cola de revision de un despacho o departamento legal interno.
- Segmentacion de contratos para asignacion a revisores: con predicciones a nivel de documento (macro F1 de 0.821) es adecuado para enrutar automaticamente contratos a abogados especializados segun el tipo de clausula detectada.
- Pre-revision en procesos de compraventa o due diligence: el modelo localiza los pasajes exactos en ventanas de 300 palabras donde aparece cada clausula, reduciendo el material que el revisor debe leer.
- Alertas sobre clausulas de no competencia: aunque con recall bajo (0.368), sirve como primera pasada para flagear contratos que requieran revision manual de este tipo de restricciones.
- Analisis de variabilidad contractual en portfolios: combinando document-level scores se pueden clasificar clausulas de terminacion por conveniencia o derechos de auditoria en conjuntos amplios de contratos de proveedores.
- Validacion continua de plantillas: integrar el modelo en pipelines que comprueben si nuevas versiones de plantillas contractuales mantienen o introducen clausulas de riesgo.
- Filtro en plataformas de gestion documental: como primera capa antes de modelos mas grandes o de revision humana, reduciendo coste computacional al procesar miles de documentos con un modelo CNN ligero.

## Benchmarks y rendimiento

Resultados sobre el split de test por contrato (sin documento compartido entre entrenamiento y test):

| Etiqueta | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Cap on Liability | 0.743 | 0.794 | 0.768 | 102 |
| Non-Compete | 0.375 | 0.368 | 0.372 | 57 |
| License Grant | 0.667 | 0.830 | 0.739 | 135 |
| Audit Rights | 0.624 | 0.791 | 0.697 | 86 |
| Termination for Convenience | 0.475 | 0.583 | 0.523 | 48 |
| Insurance | 0.744 | 0.871 | 0.803 | 70 |

| Metrica agregada | Valor |
|---|---:|
| Macro F1 a nivel de chunk | 0.650 |
| Macro F1 a nivel de documento | 0.821 |
| Macro AP a nivel de documento (noisy-or) | 0.894 |

Umbrales calibrados por etiqueta:

| Etiqueta | Umbral ventana | Umbral contrato |
|---|---:|---:|
| Cap on Liability | 0.60 | 0.39 |
| Non-Compete | 0.29 | 0.75 |
| License Grant | 0.71 | 0.73 |
| Audit Rights | 0.70 | 0.17 |
| Termination for Convenience | 0.62 | 0.74 |
| Insurance | 0.73 | 0.26 |

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un TextCNN de tamano reducido es plausible ejecutarlo en CPU, aunque no se publican cifras concretas de memoria.
- GPU recomendadas: no disponible. Por arquitectura de tipo CNN ligera, cualquier GPU consumer deberia ser suficiente, aunque no se aportan mediciones.
- Ejecucion en GPU consumer: previsiblemente si, dado que no es un transformer de gran tamano y el repo ocupa 0.0 GB; falta confirmacion empirica del autor.
- Opciones de despliegue: runtime propio del repositorio de entrenamiento (`legal_risk_classifier.runtime.CNNRuntime`) y demo web en navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y por su arquitectura previsiblemente no son aplicables.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada para una comparativa con numeros (parametros, contexto, F1 en CUAD o licencia). El unico punto de referencia directo es CUAD v1 como dataset, pero no se aportan resultados de otros modelos.

## Limitaciones y advertencias

- Entrenado sobre 368 contratos. La etiqueta mas rara, Non-Compete, aparece en alrededor del 1,5 % de las ventanas y es la de peor rendimiento (F1 de 0.372), por lo que sus predicciones no son fiables para uso autonomo.
- Varianza entre ejecuciones de aproximadamente ±0,03 de macro F1 con ajustes identicos: diferencias pequenas entre checkpoints no son significativas.
- CUAD esta compuesto por contratos comerciales estadounidenses; el comportamiento en otras jurisdicciones o familias contractuales no esta probado.
- Usar umbrales fijos de 0,5 degrada el recall; es necesario aplicar los umbrales por etiqueta calibrados sobre validacion.
- El modelo es un artefacto de investigacion y no constituye asesoramiento legal: funciona como ayuda de triaje para localizar clausulas que un abogado debe leer, no como sustituto.
- No soporta otros idiomas distintos del ingles.
- Metadatos de Hugging Face indican un tamano de repo de 0.0 GB, lo que puede indicar que los pesos no estan alojados en el repositorio o se gestionan fuera de Hugging Face; verificar antes de integrarlo en produccion.
- Sin acceso a carga estandar via transformers; la dependencia del runtime del repositorio de entrenamiento o de la demo web anade riesgo de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/KenX049/cuad-clause-risk-cnn
- Repositorio de codigo y runtime: https://github.com/ManasDasri/NNDL
- Demo web: https://nndl.nyxenn.xyz/demo/
- Dataset CUAD v1: https://www.atticusprojectai.org/cuad
- Dataset en Hugging Face: theatticusproject/cuad (referenciado en los metadatos del modelo)
