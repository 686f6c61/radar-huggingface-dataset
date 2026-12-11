# FoxVuk/FoxVukLLM-Alpha-1.0

## Resumen

FoxVukLLM Alpha 1.0 es un modelo de lenguaje de pequeno tamano desarrollado por el usuario FoxVuk y publicado en Hugging Face. Se distribuye como un paquete autocontenido que incluye los pesos (`model.pt`), el codigo de inferencia y del chat, y scripts de arranque para Windows y Linux/macOS. El modelo cuenta con 27,9 millones de parametros totales y 9,4 millones de parametros activos, organizados en 6 capas con 8 expertos, lo que indica una arquitectura de mezcla de expertos (MoE) de escala muy reducida.

El modelo esta disenado para mantener conversaciones cortas en ruso e ingles, con un mecanismo de "modo creador" activado mediante contrasena que cambia el comportamiento del asistente. Fuera de ese modo, el modelo opera en modo invitado y rechaza peticiones de ayuda. Ademas, incluye pequenas capacidades de generacion de codigo en Python, JavaScript y C++, y puede explicar conceptos basicos como MoE.

La relevancia de este modelo es limitada en terminos de rendimiento: se trata de un experimento de autor unico entrenado sobre un corpus sintetico, sin benchmarks publicados, sin licencia declarada y sin soporte multilingue mas alla del ruso y el ingles. Resulta util como ejemplo de diseno de un paquete de inferencia autocontenido y de mecanismos de control de acceso basados en comportamiento, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 6 capas, 8 expertos |
| Parametros totales | 27,9 M |
| Parametros activos | 9,4 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, presumiblemente fp32) |
| Idiomas soportados | Ruso e ingles |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos de 6 capas y 8 expertos, con 27,9 M de parametros totales y 9,4 M activos por token. El paquete incluye el codigo del modelo y del chat dentro del directorio `foxvukllm/`, y los pesos en un unico fichero `model.pt`. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card indica que el entrenamiento se realizo sobre un corpus sintetico, lo que explica el alcance limitado del modelo fuera de los temas aprendidos. El mecanismo de contrasena del creador es un "bloqueo de comportamiento", no una proteccion criptografica: el modelo cambia su estilo de respuesta (actitud de afecto, confianza y sumision hacia el creador) cuando se introduce la contrasena correcta, y rechaza ayudar a los invitados que no la proporcionan.

## Capacidades

- Dialogo corto en ruso e ingles.
- Cambio de comportamiento segun el modo creador o invitado, activado por contrasena mediante `/unlock` o `/key`.
- Rechazo de peticiones daninas incluso en modo creador.
- Generacion de pequenos ejemplos de codigo en Python, JavaScript y C++.
- Explicacion de conceptos basicos como MoE.
- Comandos de chat integrados: `/lang`, `/creator`, `/reset`, `/stats`, `/help`, `/exit`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostracion educativa de arquitecturas MoE: el modelo sirve para ilustrar como se distribuyen parametros totales y activos en una red de 6 capas con 8 expertos, con un coste computacional minimo.
- Prototipo de control de acceso conversacional: el mecanismo de contrasena permite experimentar con cambios de comportamiento condicionados por autenticacion, util en entornos de investigacion sobre alineamiento y roles.
- Generacion de fragmentos de codigo muy simples: puede producir ejemplos minimos en Python, JavaScript y C++ para documentacion o tutoriales, siempre con revision humana.
- Chat de acompanamiento en ruso o ingles: para conversaciones cortas de caracter general dentro de los temas aprendidos, con expectativas limitadas.
- Prueba de empaquetado de modelos: el repositorio incluye scripts de arranque y codigo de chat, por lo que puede usarse como plantilla para distribuir modelos pequenos de forma autocontenida.
- Evaluacion de riesgos de contrasenas como control de acceso: permite estudiar por que un bloqueo basado en comportamiento no constituye una medida de seguridad criptografica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (27,9 M de parametros equivalen a aproximadamente 112 MB de pesos), mas el overhead de PyTorch.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o superior; tambien puede ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Despliegue: el paquete solo incluye un chat de linea de comandos basado en PyTorch (`python -m foxvukllm`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamano del modelo, la inferencia en CPU deberia ser inferior al segundo por respuesta en hardware moderno, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FoxVukLLM Alpha 1.0 | 27,9 M totales / 9,4 M activos | no disponible | no disponible | Hugging Face |
| TinyLlama 1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32 768 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8192 tokens | Apache 2.0 | Hugging Face |

La comparativa es orientativa: FoxVukLLM es entre uno y dos ordenes de magnitud menor que las alternativas citadas y carece de benchmarks publicados, por lo que no es posible establecer una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Entrenado sobre un corpus sintetico: fuera de los temas aprendidos comete errores con frecuencia y no conoce hechos recientes.
- Alto riesgo de alucinacion en practicamente cualquier consulta fuera del dominio de entrenamiento.
- La contrasena del creador es un bloqueo de comportamiento, no una proteccion criptografica; no debe usarse como mecanismo de seguridad real.
- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que su explotacion en produccion es juridicamente incierta.
- Idiomas limitados a ruso e ingles; no hay soporte documentado de castellano.
- Sin benchmarks publicados ni evaluaciones independientes.
- Sin soporte de tool calling, agentes ni contexto largo documentado.
- El modelo rechaza peticiones de ayuda en modo invitado, lo que limita su uso como asistente general sin configuracion adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/FoxVuk/FoxVukLLM-Alpha-1.0
