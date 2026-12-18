# 2665su/charlock

## Resumen

CharLock v2 es un adaptador LoRA en chino entrenado sobre el modelo base Qwen/Qwen3-8B-Base, desarrollado por el usuario 2665su. Su proposito es la refinacion de la puntuacion y el ritmo en texto narrativo chino (novelas, guiones de series cortas y prosa en general), ajustando principalmente el uso de puntos, comas y pausas en las zonas de narracion. No es un modelo autonomo, sino un adaptador PEFT que requiere el modelo base y, segun el autor, un decodificador con restricciones (CharLock) que preserva el orden exacto de los caracteres y protege literalmente el contenido entre comillas.

El adaptador tiene rango LoRA 16 y alpha 32, con un tamano de repositorio de 0,2 GB y licencia marcada como "other" (placeholder pendiente de confirmacion). Es relevante para tareas de postprocesado editorial en chino donde se exige fidelidad absoluta al texto original: la combinacion del LoRA con el decodificador restringido garantiza que no se reescriban palabras, solo se ajuste la puntuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B-Base |
| Parametros totales | 8B (modelo base) + adaptador LoRA rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-8B-Base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | other (placeholder; pendiente de confirmar) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-8B-Base (revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4`) mediante PEFT LoRA con rango 16 y alpha 32. El checkpoint publicado corresponde al paso `step-041`, con SHA-256 de pesos `21a3d9195d90ef54bf6f7659750da0238331f441c3d90ef68fe75262e3eb2a98`. La innovacion tecnica clave no reside solo en el LoRA, sino en su uso conjunto con un decodificador con restricciones (constrained decoding) llamado CharLock, que fuerza que la secuencia de caracteres del texto de salida coincida exactamente con la del texto de entrada y protege los fragmentos entre comillas (incluidas comillas chinas, anidadas y ASCII) para que el dialogo no se modifique.

El entrenamiento se realizo con corpus interno no publicado. El autor reporta una perdida de validacion de 0,03758 y una precision de token objetivo de 0,9860. La evaluacion interna consistio en una regresion sobre 11 documentos comprobando fidelidad del orden de caracteres y preservacion literal del dialogo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Refinamiento de puntuacion en chino: ajusta puntos, comas y pausas en narracion manteniendo intacto el resto del texto.
- Preservacion exacta del orden de caracteres mediante el decodificador CharLock (campo de auditoria `character_order_exact`).
- Proteccion literal del dialogo entre comillas chinas, anidadas y ASCII (campo `dialogue_exact_match`).
- Generacion de texto en chino dentro del pipeline `charlock rewrite`.
- Modo de uso con o sin adaptador: el decodificador puede aplicarse solo sobre el modelo base.
- Generacion de un fichero de auditoria JSON (`output.audit.json`) con campos `fallback`, `character_order_exact`, `dialogue_exact_match` y `adapter_sha256`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido (no disponibles en la informacion).

## Casos de uso

- Postprocesado editorial de novelas en chino: el pipeline `charlock rewrite` recibe un capitulo y devuelve el mismo texto con la puntuacion normalizada, verificable mediante el fichero de auditoria que confirma que no se ha alterado ningun caracter.
- Revision de guiones de series cortas (短剧): el adaptador ajusta las pausas en las acotaciones y respeta literalmente las lineas de dialogo, lo que evita introducir cambios en las replicas de los personajes.
- Control de calidad en pipelines de publicacion: integrar el comando en un flujo CI que valide `character_order_exact: true` y `dialogue_exact_match: true` antes de aprobar un manuscrito para maquetacion.
- Limpieza de transcripciones o textos generados por otros modelos: normalizar comas y puntos sin riesgo de reescritura lexica, util cuando el contenido debe permanecer fiel al original por requisitos legales o editoriales.
- Procesado por lotes de corpus narrativos: al ser un LoRA de 0,2 GB sobre un base de 8B, puede cargarse una vez el modelo base y aplicar el adaptador sobre muchos documentos, segmentando por parrafos o frases.
- Herramienta de escritorio para autores: el CLI `charlock rewrite input.txt --output output.txt --adapter 2665su/charlock` permite a un escritor revisar la puntuacion de un borrador sin enviar el texto a servicios externos.
- Evaluacion comparativa de puntuacion: usar el modo sin adaptador (solo base + decodificador) frente al modo con adaptador para medir la mejora introducida por el LoRA en un corpus propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas internas de entrenamiento y regresion:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 0,037579910184955614 |
| Precision de token objetivo | 0,9860250793171174 |
| Documentos en regresion interna | 11 |
| Fidelidad de orden de caracteres | verificada en los 11 documentos |
| Preservacion literal de dialogo | verificada en los 11 documentos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3-8B-Base y de la cuantizacion elegida (el adaptador LoRA en si ocupa 0,2 GB).
- GPU recomendadas: no disponible. Por el tamano del base (8B), cabria esperar ejecucion en GPUs consumer de gama alta y en aceleradores de datacenter, pero el autor no lo especifica.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: el autor documenta el CLI `charlock` instalado via `pip install git+https://github.com/superwudi6669-cyber/charlock.git`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; ademas, el autor advierte que llamar directamente a `model.generate()` no reproduce el efecto del decodificador con restricciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para refinamiento de puntuacion en chino con decodificacion restringida).

## Limitaciones y advertencias

- Solo ajusta puntuacion y segmentacion; no reescribe vocabulario, no corrige la trama, no verifica hechos ni garantiza calidad literaria.
- Requiere el decodificador CharLock para obtener el comportamiento anunciado; un `model.generate()` estandar sobre el LoRA no produce el mismo resultado.
- Si las comillas del texto de entrada estan mal emparejadas, se activa la logica de proteccion o de fallback; conviene revisar la entrada antes de procesar.
- Los textos largos deben trocearse por parrafos o frases naturales.
- El resultado debe revisarse manualmente antes de publicar.
- Licencia "other" es un placeholder: el autor indica que la licencia final del adaptador depende de la autorizacion del corpus de entrenamiento y de la licencia de pesos derivados; la licencia del base se rige por la model card oficial de Qwen.
- El corpus de entrenamiento es interno y no se publica, lo que impide auditar la composicion de datos ni reproducir la evaluacion.
- La evaluacion se limita a 11 documentos internos, muestra muy pequena para extrapolar rendimiento en produccion.
- El modelo esta orientado exclusivamente a chino; no se declara soporte multilingue.
- Riesgo de sesgos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el diseno con decodificacion restringida reduce el riesgo de insercion de texto nuevo, pero no lo elimina en caso de fallback.

## Enlaces

- Hugging Face: https://huggingface.co/2665su/charlock
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio GitHub: https://github.com/superwudi6669-cyber/charlock
