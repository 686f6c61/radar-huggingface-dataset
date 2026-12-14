# KenX049/cuad-clause-risk-cnn

## Resumen

cuad-clause-risk-cnn es un clasificador multi-etiqueta de texto (TextCNN, no un transformer generativo) desarrollado por KenX049 que detecta seis tipos de clausulas relevantes para la evaluacion de riesgo en contratos comerciales. Esta ajustado sobre CUAD v1 (Atticus Project), un corpus de contratos comerciales estadounidenses anotados a nivel de clausula. El modelo no genera texto ni razona: emite seis salidas sigmoideas independientes, una por etiqueta, sobre ventanas de contrato.

El problema que resuelve es el triaje documental: localizar rapidamente clausulas como limite de responsabilidad, no competencia, concesion de licencia, derechos de auditoria, terminacion por conveniencia y seguro, que un revisor humano deberia leer con atencion. La eleccion de una CNN sobre embeddings en lugar de un transformer se justifica por el coste: las ventanas son de 300 palabras y el modelo opera sobre contratos completos mediante agregacion de ventanas, sin necesidad de una ventana de contexto de miles de tokens.

Es relevante ahora como ejemplo de pipeline legal de bajo coste y como referencia metodologica: el autor documenta con detalle las decisiones de diseno (ventanas solapadas, perdida ponderada por desbalanceo, umbrales por etiqueta, particion por contrato) y reporta F1 a nivel de fragmento y a nivel de documento. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que debe tratarse como artefacto de investigacion, no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TextCNN (red convolucional sobre embeddings de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 300 palabras con 100 palabras de solapamiento; sin limite de contexto global |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (no compatible con `from_pretrained`; se carga mediante el runtime del repositorio de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es una TextCNN: convoluciones sobre representaciones de tokens que producen seis logits independientes, cada uno pasado por una sigmoide. No es un transformer y no expone una interfaz `from_pretrained`. La inferencia a nivel de documento se obtiene combinando las predicciones de todas las ventanas del contrato mediante noisy-or.

El entrenamiento usa CUAD v1, con 358 contratos. Los documentos se fragmentan en ventanas de 300 palabras con 100 de solapamiento, porque el 97% de los contratos de CUAD superan un contexto de 512 tokens y el 70% superan 4096. Una ventana recibe etiqueta cuando se solapa de forma significativa con un span anotado. La perdida es BCE ponderada por la relacion negativos-positivos de cada etiqueta, que oscila entre 22x y 68x; el 85% de las ventanas no lleva ninguna etiqueta, de modo que una perdida sin ponderar colapsa a predecir la clase negativa. La particion train/validacion/test se asigna por contrato, nunca por ventana, para evitar fuga de informacion entre fragmentos del mismo documento. Los umbrales de decision se ajustan por etiqueta en validacion, de forma separada para ventana y para contrato.

## Capacidades

- Clasificacion multi-etiqueta de fragmentos de contrato en seis categorias: Cap on Liability, Non-Compete, License Grant, Audit Rights, Termination for Convenience e Insurance.
- Agregacion a nivel de documento: combina las puntuaciones de todas las ventanas mediante noisy-or para decidir si el contrato contiene cada clausula.
- Umbrales diferenciados por etiqueta y por nivel (ventana frente a contrato), configurables.
- Procesamiento de contratos de longitud arbitraria mediante fragmentacion en ventanas.
- Salidas de probabilidad por etiqueta, utiles para priorizar revision.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto.
- Solo ingles.

## Casos de uso

- Triaje de revision contractual: dado un lote de contratos, el modelo marca que documentos contienen clausulas de limite de responsabilidad o no competencia, de modo que el equipo legal priorice la lectura. La agregacion noisy-or a nivel de documento (macro F1 0.846) lo hace adecuado para esta fase de filtrado.
- Extraccion de clausulas de seguro y concesion de licencia: son las dos etiquetas con mejor F1 a nivel de fragmento (0.844 y 0.786), por lo que sirven para construir indices de clausulas buscables en repositorios documentales.
- Deteccion de derechos de auditoria en due diligence: con recall 0.793 a nivel de fragmento, el modelo localiza pasajes que otorgan derechos de inspeccion, utiles en procesos de adquisicion.
- Alerta temprana sobre terminacion por conveniencia: identifica contratos que permiten a la contraparte resolver unilateralmente, un riesgo operativo que conviene revisar antes de firmar.
- Preprocesado para pipelines de extraccion: las ventanas marcadas como positivas pueden enviarse a un modelo generativo o a un revisor humano, reduciendo el volumen de texto a procesar.
- Investigacion en NLP legal: el codigo y las decisiones metodologicas (perdida ponderada, particion por contrato, umbrales por etiqueta) sirven como linea base reproducible sobre CUAD.
- Demostracion interactiva sin instalacion: la demo web permite probar contratos en el navegador, util para validar el comportamiento antes de integrarlo.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test retenido, con particion por contrato.

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| Cap on Liability | 0.760 | 0.731 | 0.745 | 104 |
| Non-Compete | 0.400 | 0.351 | 0.374 | 57 |
| License Grant | 0.806 | 0.767 | 0.786 | 146 |
| Audit Rights | 0.651 | 0.793 | 0.715 | 87 |
| Termination for Convenience | 0.491 | 0.540 | 0.514 | 50 |
| Insurance | 0.877 | 0.814 | 0.844 | 70 |

Agregados reportados: macro F1 a nivel de fragmento 0.663; macro F1 a nivel de documento 0.846; macro AP a nivel de documento 0.904.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser una TextCNN de pequeno tamano, la inferencia cabe con holgura en cualquier GPU consumer, pero el autor no publica el numero de parametros ni cifras de memoria.
- GPU recomendadas: no disponible. No se requiere GPU dedicada para un modelo de esta familia; una CPU moderna es suficiente para lotes moderados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se especifica el minimo.
- Opciones de despliegue: el runtime propio del repositorio de entrenamiento (`legal_risk_classifier.runtime.CNNRuntime`) y la demo web. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un transformer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| cuad-clause-risk-cnn | TextCNN multi-etiqueta | no disponible | ventanas de 300 palabras | MIT | 6 etiquetas, macro F1 documento 0.846 |
| Alternativas basadas en transformers ajustados sobre CUAD (p. ej. Legal-BERT) | Transformer encoder | no disponible | 512 tokens | variable | No se dispone de cifras comparables en la informacion proporcionada |
| Modelos generativos legales (p. ej. familias Llama o Mistral ajustadas) | Transformer decoder | miles de millones | 8k-128k | variable | No comparables en coste ni en tarea |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado sobre solo 358 contratos; la etiqueta mas rara, Non-Compete, aparece en torno al 1,5% de las ventanas y es la mas debil (F1 0.374).
- Varianza entre ejecuciones de aproximadamente ±0.03 de macro F1 con la misma configuracion, por lo que diferencias pequenas entre checkpoints no son significativas.
- CUAD contiene contratos comerciales estadounidenses; el comportamiento en otras jurisdicciones o familias contractuales no esta probado.
- Usar umbrales fijos de 0.5 reduce el recall; es necesario aplicar los umbrales por etiqueta publicados.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la deteccion de clausulas.
- Solo ingles.
- El autor lo declara explicitamente artefacto de investigacion y no asesoramiento legal: es una ayuda de triaje para localizar clausulas que un abogado debe leer, no un sustituto de su lectura.
- Sin descargas ni validacion externa en el momento de la consulta; no hay evidencia de uso en produccion.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y la falta de validacion externa desaconsejan su uso como unico mecanismo de decision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KenX049/cuad-clause-risk-cnn
- Codigo de entrenamiento: https://github.com/ManasDasri/NNDL
- Demo interactiva: https://www.algorithmicbit.tech/NNDL/demo/
- Dataset CUAD: https://www.atticusprojectai.org/cuad
- Dataset en Hugging Face: https://huggingface.co/datasets/theatticusproject/cuad
