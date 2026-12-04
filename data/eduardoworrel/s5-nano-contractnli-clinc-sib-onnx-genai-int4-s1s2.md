# eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2

## Resumen

S5-nano ContractNLI + CLINC150 + SIB-200 es un especialista multitarea construido sobre el modelo base maritaca-ai/S5-nano (Maritaca AI, licencia Apache-2.0). Lo desarrolla el usuario eduardoworrel y su funcion es resolver tres tareas de clasificacion mediante cabezas dedicadas ("decision heads") sobre una misma pasada forward: inferencia de clausulas en acuerdos de confidencialidad (ContractNLI), deteccion de consultas fuera de dominio en un asistente conversacional (CLINC150) y clasificacion tematica multilingue ingles/portugues (SIB-200). Cada decision se devuelve tipada, con una probabilidad y un margen, lo que permite aplicar politicas de escalado.

La propuesta tecnica es un esquema dual "System 1 / System 2": una pasada rapida y determinista produce la respuesta tipada y, solo cuando el margen cae por debajo de un umbral calibrado por el usuario, se invoca una segunda fase generativa para explicar o revisar la decision. El modelo se distribuye como grafo ONNX int4 para onnxruntime-genai y WebGPU, con un peso de descarga de 2,44 GB, y esta pensado para ejecutarse integramente en el navegador mediante la libreria s1s2.

Es relevante porque demuestra un patron de despliegue poco habitual: clasificadores especializados con salida estructurada y calibrada, ejecutables en cliente (Chrome con WebGPU) sin backend GPU, con registros de fidelidad frente al modelo PyTorch bf16 de referencia. El modelo base S5-nano emplea capas GatedDeltaNet, lo que condiciona los requisitos de hardware (no hay kernel CPU para el grafo WebGPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base S5-nano (Maritaca AI) con capas GatedDeltaNet; cabezas de decision por tarea sobre el modelo congelado; exportado a grafo ONNX para onnxruntime-genai |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ContractNLI: hasta 2.048 tokens de NDA; contexto global del modelo base: no disponible |
| Tipos de cuantizacion | int4 (grafo onnxruntime-genai para WebGPU); adaptador PyTorch bf16 de referencia disponible en el repo LoRA |
| Idiomas soportados | Ingles y portugues (SIB-200 en/pt); ContractNLI y CLINC150 en ingles |
| Licencia | CC BY-SA 4.0 (por la inclusion de SIB-200, ShareAlike) |
| Formato de pesos | ONNX (onnxruntime-genai, int4); adaptador y cabezas en PyTorch en el repo LoRA asociado |

## Arquitectura y entrenamiento

El modelo parte de maritaca-ai/S5-nano y anade una cabeza de decision por tarea (ContractNLI, CLINC150, SIB-200 en y pt) entrenada sobre el modelo congelado. Cada cabeza lee el prompt con un conjunto fijo de palabras de opcion (por ejemplo, "Entailment", "Contradiction", "Not mentioned" para ContractNLI; "Yes"/"No" para CLINC150; siete etiquetas tematicas para SIB-200) y emite una distribucion de probabilidad sobre esas opciones en una sola pasada forward. El diseno sigue el esquema System 1 / System 2: la decision tipada es la via rapida y la generacion se reserva para los casos de margen bajo, escalables mediante un umbral calibrado con datos etiquetados propios (`thresholdFromQuantile`).

El entrenamiento combina tres datasets publicos: ContractNLI (Koreeda y Manning, 2021; CC BY 4.0), CLINC150 (Larson et al., 2019; CC BY 3.0) y SIB-200 (Adelani et al., 2024; CC BY-SA 4.0). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La receta de entrenamiento y la cabeza pointer se atribuyen al proyecto Kev (Apache-2.0), y la idea del split System 1 / System 2 y la puerta por margen a CT0 de Alias Robotics. Se incluye ademas una cabeza de evidencia (`heads/evidence_cnli/`) que selecciona el fragmento del contrato que sustenta la decision, aunque la version 0.1 de s1s2 aun no la explota.

## Capacidades

- Clasificacion de inferencia en contratos (ContractNLI): determina si un NDA implica, contradice o no menciona una hipotesis dada, con salida tipada, probabilidad y margen.
- Deteccion de consultas fuera de alcance (CLINC150): clasificacion binaria dentro/fuera de dominio para asistentes conversacionales.
- Clasificacion tematica multilingue (SIB-200): siete categorias (ciencia/tecnologia, viaje, politica, deportes, salud, entretenimiento, geografia) en ingles y portugues.
- Decision en una sola pasada forward con probabilidad y margen por respuesta.
- Escalado a generacion (System 2) cuando el margen cae por debajo de un umbral calibrado; la respuesta tipada se conserva.
- Generacion de texto explicativo breve sobre la decision tomada (`s.generate`).
- Ejecucion en navegador con WebGPU mediante la libreria s1s2 (JavaScript/TypeScript).
- Soporte de multiples manifiestos por tarea (`manifest.cnli.json`, `.clinc`, `.sib_en`, `.sib_pt`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso general.

## Casos de uso

- Revision automatizada de NDA en el navegador: un equipo legal puede cargar un contrato de hasta 2.048 tokens y comprobar si una clausula concreta se implica, se contradice o no se menciona, sin enviar el documento a un servidor, gracias al grafo ONNX int4 ejecutado en WebGPU.
- Triaje de consultas en asistentes conversacionales: CLINC150 permite descartar en una sola pasada las preguntas fuera de alcance antes de invocar un LLM mayor, reduciendo coste y latencia en produccion.
- Enrutado tematico de noticias o documentos: SIB-200 en ingles y portugues clasifica el contenido en siete categorias para alimentar sistemas de recomendacion o indexacion.
- Gate de calidad con escalado selectivo: usando el margen calibrado, solo las decisiones dudosas pasan a System 2 (generacion), lo que abarata el pipeline manteniendo trazabilidad de la decision tipada.
- Auditoria y explicabilidad: la cabeza de evidencia y la generacion de una frase justificativa permiten registrar por que se tomo cada decision, util en entornos regulados.
- Aplicaciones de privacidad por diseno: al ejecutarse integramente en el cliente, es adecuado para procesar contratos o consultas sensibles sin salida de datos a la nube.
- Prototipado rapido de clasificadores especializados: el patron de cabezas sobre un modelo base congelado sirve de plantilla para anadir nuevas tareas con pocas etiquetas.

## Benchmarks y rendimiento

Resultados medidos sobre el build ONNX int4 con ONNX Runtime CUDA (A40) y splits de test oficiales, con balanced accuracy por cabeza:

| Conjunto de test | Balanced accuracy (%) |
|---|---|
| CLINC150 fuera de alcance, n = 2.000 (azar 50) | 93,7 |
| ContractNLI, n = 1.190 (azar 33,3) | 78,1 |
| SIB-200 ingles, n = 204 (azar 14,3) | 90,7 |
| SIB-200 portugues, n = 204 (azar 14,3) | 90,8 |

En navegador (Chrome, WebGPU, Apple M2 Pro) sobre el split de desarrollo: CLINC150 93,1 y ContractNLI 77,1. Los registros de fidelidad cubren n = 992 items de desarrollo (ContractNLI 442 y CLINC150 550) frente al modelo PyTorch bf16 del especialista: la decision coincide en el 97,3 % de los items con lectura por cabeza (intervalo del 95 %: 96,1 a 98,1) y en el 95,3 % con lectura de logits. Las cabezas SIB-200 no tienen fidelidad medida por falta de salidas de referencia en desarrollo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la descarga del grafo int4 es de 2,44 GB.
- GPU recomendadas: el grafo esta pensado para WebGPU; las mediciones de referencia se hicieron en una A40 (servidor) y en una Apple M2 Pro (navegador).
- GPU de consumo: ejecutable en navegador con WebGPU (probado en Apple M2 Pro); no hay kernel CPU para las capas GatedDeltaNet, por lo que la ejecucion sin GPU no esta soportada.
- Opciones de despliegue: onnxruntime-genai con WebGPU a traves de la libreria s1s2 (`@s1s2/web`); el adaptador PyTorch bf16 esta disponible en el repo LoRA para servir en GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S5-nano ContractNLI + CLINC150 + SIB-200 (este) | no disponible | 2.048 tokens (ContractNLI) | Cabezas de decision + System 1/2, ONNX int4 WebGPU | CC BY-SA 4.0 | Hugging Face, navegador |
| maritaca-ai/S5-nano (base) | no disponible | no disponible | Modelo generativo base sin cabezas de tarea | Apache-2.0 | Hugging Face |
| eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-LoRA | no disponible | no disponible | Adaptador LoRA y cabezas en PyTorch (sin export ONNX) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El grafo ONNX int4 solo funciona con WebGPU; no existe kernel CPU para las capas GatedDeltaNet, lo que impide desplegarlo en entornos sin GPU compatible.
- ContractNLI solo admite NDA de hasta 2.048 tokens; contratos mas largos quedan fuera de alcance.
- CLINC150 se plantea como clasificacion binaria dentro/fuera de alcance, no como clasificacion de las 150 intenciones.
- Las etiquetas de SIB-200 en portugues se proyectan desde el ingles, lo que puede introducir sesgo de traduccion.
- Las cabezas solo reconocen las palabras de opcion exactas con las que se entrenaron; cualquier variacion en el prompt invalida la lectura de la cabeza.
- La cabeza de evidencia no esta integrada en s1s2 0.1; solo se incluye en `heads/evidence_cnli/`.
- Fidelidad medida unicamente en desarrollo y para ContractNLI y CLINC150; las cabezas SIB-200 no tienen verificacion frente al modelo de referencia.
- Licencia CC BY-SA 4.0 con clausula ShareAlike: el uso comercial es posible, pero las obras derivadas deben distribuirse bajo la misma licencia y mantener la atribucion de SIB-200, ContractNLI, CLINC150 y el modelo base.
- Riesgo de alucinacion en la fase generativa (System 2); la decision tipada de System 1 es la fuente autoritativa.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de los splits oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Adaptador y cabezas en PyTorch: https://huggingface.co/eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-LoRA
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Receta de entrenamiento (Kev): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
