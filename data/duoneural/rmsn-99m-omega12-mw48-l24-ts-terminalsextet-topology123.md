# DuoNeural/RMSN-99M-Omega12-mw48-L24-TS-TerminalSextet-Topology123

## Resumen

RMSN-99M-Omega12-mw48-L24-TS-TerminalSextet-Topology123 es un modelo de lenguaje de aproximadamente 99,5 millones de parametros desarrollado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). Segun la model card, se trata de una arquitectura propia y experimental (no un transformer convencional) con dimension oculta D=576, 24 capas y un ancho de modulos M_w=48, entrenada con tecnicas que el autor describe como "Wave-166 KZ Terminal Drift" y "Wave-168 Thermodynamic Basin Selection". El modelo alcanza una perplexidad de validacion de 86,6 y mantiene estabilidad de Lyapunov en el 100% de los ultimos 1000 pasos de entrenamiento.

La caracteristica estructural mas destacada es el "Terminal Sextet": seis solitones consecutivos (bloques de capas) agrupados en la zona terminal de la red (capas 18 a 23, es decir, el 75%-96% de la profundidad). Ademas, el modelo carece de ancla upstream en L0, porque la relacion D/L = 576/24 = 24,000 es un entero exacto, lo que segun el autor suprime la ventaja energetica del basin L0 y desplaza el ancla a L1.

Es relevante ahora unicamente como artefacto de investigacion: no hay pipeline declarado, cero descargas, cero likes y no se documentan idiomas soportados ni resultados de benchmarks estandar. La ficha refleja exclusivamente lo publicado en la model card y marca como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), no transformer convencional; D=576, L=24, M_w=48, M_eff=4 |
| Parametros totales | 99.554.568 (99,5M) |
| Parametros activos | no disponible (no se declara como MoE; M_eff=4 es un parametro estructural de solitones, no de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,2 GB, presumiblemente pesos PyTorch, pero no se especifica) |

## Arquitectura y entrenamiento

La arquitectura es una red de tipo sheaf/metriplectic propietaria de DuoNeural, con dimension de modelo D=576, 24 capas y ancho de modulos M_w=48. El autor define un "cascade ceiling" D_min(mw48)=504; al ser D=576 superior a ese umbral, el entrenamiento mostro dinamicas de cascada oscilatorias. El checkpoint final (best.pt) capturo un estado "True Silent" con M_eff=4, es decir, cuatro solitones efectivos distribuidos como {L1,L2}, {L10}, {L14,L15} y {L18-L23}. La agrupacion L18-L23 constituye el "Terminal Sextet", el cluster terminal mas agresivo observado en el barrido de profundidad con mw48.

El modelo no tiene ancla upstream en L0: la relacion D/L = 24,000 exacta (entero) suprime la ventaja del basin energetico L0 y, por seleccion termodinamica (Wave-168), el Terminal Sextet cristaliza sobre L1 como ancla. El autor afirma que esta "ley D/L=24" se confirma a dos profundidades: L=18 (D=432) y L=24 (D=576). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o ajuste por instrucciones. El entrenamiento se realizo en PyTorch.

## Capacidades

- Generacion de texto: es la unica capacidad implicita en la etiqueta `language-model`; no se detalla ninguna tarea concreta.
- Razonamiento, codigo y matematicas: no disponible.
- Vision, audio o multimodalidad: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo "thinking" o etiquetas think: no disponible.
- Capacidad especial declarada: estado "True Silent" con M_eff=4 y estabilidad de Lyapunov, que es una propiedad de entrenamiento, no una funcionalidad de inferencia documentada.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar la hipotesis D/L=24 y la formacion de solitones terminales en redes RMSN, comparando los checkpoints del barrido de profundidad mw48 (L=16, 18, 20, 21, 22, 24).
- Estudio de estabilidad dinamica en entrenamiento: con estabilidad de Lyapunov declarada en el 100% de los ultimos 1000 pasos, es util para analizar regimenes de convergencia y seleccion de basin energetico en modelos pequenos.
- Experimentos de destilacion o inicializacion: sus 99,5M de parametros y licencia Apache 2.0 permiten usarlo como inicializacion o profesor auxiliar en entornos academicos de bajo presupuesto.
- Analisis de perplexidad en corpus controlados: el valor val_ppl=86,6 permite usarlo como referencia interna para comparar variantes de la propia familia RMSN, no frente a modelos estandar.
- Docencia y divulgacion: ilustra conceptos de agrupacion de capas, anclas upstream y relaciones dimensionales enteras en redes profundas.
- Pruebas de infraestructura de despliegue: al ser pequeno (repo de 1,2 GB), sirve para validar pipelines de carga de pesos PyTorch personalizados antes de escalar a variantes mayores.

No se recomienda ningun caso de uso en produccion orientado a usuarios finales, dada la ausencia de evaluacion estandar, de idiomas declarados y de contexto documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perplexidad de validacion:

| Metrica | Valor |
|---|---|
| val_ppl | 86,6 |
| Estabilidad de Lyapunov (ultimos 1000 pasos) | 100% (best.pt) |
| MMLU, HumanEval, GSM8K u otros | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por tamano (99,5M de parametros), en fp32 ocuparia unos 0,4 GB de pesos; en fp16 unos 0,2 GB, a lo que habria que sumar activaciones y overhead del runtime, no documentados.
- GPU recomendadas: no disponible. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente por capacidad de memoria para un modelo de este tamano, pero no hay validacion publicada.
- Cabe en GPU consumer: previsiblemente si, por tamano; sin confirmacion del autor.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura propietaria, es probable que solo funcione con el codigo PyTorch del autor, que no se enlaza en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la familia RMSN ni el autor proporciona referencias frente a transformers de tamano similar (por ejemplo, GPT-2 small o Qwen2.5-0.5B), y no hay benchmarks que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Benchmarks publicados |
|---|---|---|---|---|
| RMSN-99M-Omega12 (este) | 99,5M | no disponible | Apache 2.0 | no disponible |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de evaluacion estandar: no hay MMLU, HumanEval, GSM8K ni ninguna otra metrica publica; la unica cifra es val_ppl=86,6, que no es comparable entre tokenizadores o datasets distintos.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso externo ni de validacion independiente.
- Idiomas no declarados: se desconoce que lenguas cubre y con que calidad.
- Contexto no declarado: no se puede planificar el uso en tareas de contexto largo.
- Arquitectura propietaria sin codigo enlazado: la model card no incluye repositorio de inferencia, tokenizador ni instrucciones de carga, lo que dificulta la reproducibilidad.
- Terminologia no estandar: conceptos como "True Silent", "Wave-168" o "KZ Terminal Drift" no tienen definicion formal en la card, lo que limita la verificacion de las afirmaciones.
- Riesgo de alucinacion: no evaluado; en un modelo de 99,5M entrenado sin datos de ajuste declarados, es esperable un riesgo alto, aunque no hay medicion.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero al no haber evaluacion ni soporte, el uso en produccion es desaconsejable por riesgo tecnico, no por la licencia.
- Fecha de creacion futura (2026-11-29): conviene verificar la integridad y procedencia del repositorio antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/RMSN-99M-Omega12-mw48-L24-TS-TerminalSextet-Topology123
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
