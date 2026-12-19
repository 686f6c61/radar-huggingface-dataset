# AI-KSK/ksk-video-77-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-77-comfyui-workflows` no es un modelo de IA, sino un repositorio de documentacion publicado por AI-KSK que recoge las notas del episodio 77 de su serie sobre flujos de trabajo con ComfyUI. El episodio analiza el uso de Wan 2.2 0928, un modelo de generacion de video de terceros, en un escenario de texto a video con una base de 28,6 GB y un regimen de cuatro pasos de muestreo.

El repositorio contiene unicamente notas, enlaces y fotogramas fijos (still frames), sin pesos, sin grafos de ComfyUI ejecutables y sin resultados de benchmarks. Su proposito es servir como companero escrito del walkthrough en video, documentando las decisiones tecnicas, los puntos de fallo y las configuraciones empleadas.

Es relevante para desarrolladores e investigadores que quieran reproducir o entender el pipeline mostrado en el episodio, pero debe quedar claro que no se distribuye ningun artefacto ejecutable ni modelo entrenado. La licencia Apache-2.0 se aplica solo al contenido del repositorio (notas y fotogramas), no a los modelos de terceros mencionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentacion, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion del repositorio) |
| Licencia | Apache-2.0 (solo para notas y fotogramas del repositorio) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

Este repositorio no contiene ningun modelo entrenado ni arquitectura propia. La model card indica explicitamente que AI-KSK no entreno los modelos de terceros utilizados, no redistribuye sus pesos y no reclama autoria sobre ellos. Lo que aporta el repositorio es el registro del episodio: la pila de software empleada (ComfyUI con nodos personalizados), el cableado del pipeline y los puntos donde dejo de funcionar.

El episodio se centra en Wan 2.2 0928, un modelo de generacion de video de terceros, ejecutado con una base de 28,6 GB y cuatro pasos de muestreo. No se proporcionan datos sobre el entrenamiento de Wan 2.2 (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas especificas del modelo, ya que esa informacion pertenece al proyecto Wan y no a este repositorio.

## Capacidades

- El repositorio no implementa capacidades de inferencia propias; documenta el uso de un modelo de video de terceros.
- Registra el brief ejecutado, la pila nombrada en el titulo y los puntos de fallo del pipeline.
- Conserva el encuadre original del episodio en lugar de una version reescrita como caso de exito.
- Publica solo lo redistribuible: notas, enlaces y fotogramas fijos.
- No incluye grafos de ComfyUI ejecutables ni archivos de pesos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue mas alla de la documentacion en ingles y chino.

## Casos de uso

- Reproduccion de un pipeline de texto a video: el lector puede seguir el walkthrough para reconstruir en su propia instancia de ComfyUI el flujo mostrado con Wan 2.2 0928, ajustando rutas de modelos y versiones de nodos.
- Formacion y documentacion tecnica: las notas y los fotogramas fijos sirven como material de referencia para explicar como se cablea un pipeline de generacion de video con ComfyUI y nodos personalizados.
- Diagnostico de fallos en pipelines de video: la seccion de problemas conocidos documenta puntos de rotura concretos que pueden ahorrar tiempo a quien monte un flujo similar.
- Evaluacion de requisitos de hardware: aunque no hay benchmark de wall-clock, el episodio describe el uso de una base de 28,6 GB y cuatro pasos, lo que orienta sobre el tipo de GPU y configuracion de offload necesarios.
- Comparacion de enfoques de muestreo: el episodio analiza por que texto a video gano mas con cuatro pasos, lo que puede servir de punto de partida para experimentos propios de reduccion de pasos.
- Referencia para creadores de contenido tecnico: el formato de registro (brief, pila, fallos, fotogramas) puede replicarse como plantilla para documentar otros episodios o experimentos.
- Seguimiento de deriva de versiones: la model card advierte que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta distinto, util para equipos que mantienen pipelines de video a largo plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de wall-clock con este repositorio, ya que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el episodio menciona una base de 28,6 GB, lo que sugiere requisitos de memoria elevados para el modelo de video de terceros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con nodos personalizados, segun el walkthrough; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card descarta publicar numeros sin parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no se proporcionan datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No se distribuye ningun grafo de ComfyUI, por lo que el repositorio no se puede ejecutar ni comparar con un setup local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de software empleadas.
- Las direcciones de video, drive y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo las notas y fotogramas del repositorio; los modelos y herramientas de terceros tienen sus propios terminos.
- No hay pesos redistribuidos ni archivos de modelo, por lo que no se puede verificar la reproducibilidad del pipeline solo con este repositorio.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo de video subyacente, ya que esa informacion corresponde al proyecto Wan y no se incluye aqui.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; debe considerarse al evaluar la independencia del contenido.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-77-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1gkHHzSEtH/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=BEuA8X_lkSI
- Companero escrito en DEV.to: https://dev.to/ai-ksk/wan-22-0928-a-286gb-base-and-four-steps-and-why-text-to-video-gained-most-3k7k
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
