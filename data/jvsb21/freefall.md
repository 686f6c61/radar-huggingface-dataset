# jvsb21/freefall

## Resumen

Freefall es una aplicación de agente de voz y pantalla para macOS publicada por el usuario jvsb21 en Hugging Face bajo el identificador `jvsb21/freefall`. No se trata de un modelo de lenguaje con pesos entrenados, sino de un software de escritorio que actúa como orquestador: captura la pantalla y la voz del usuario, planifica acciones mediante un modelo de lenguaje externo y ejecuta clics y pulsaciones de teclado en el Mac.

El sistema es agnóstico respecto al modelo: funciona con OpenAI, Anthropic, Google Gemini, OpenRouter o un modelo ejecutado localmente. Su propuesta diferencial es la división en dos roles, un modelo planificador que escribe una orden por línea y un modelo de decisión rápido que responde preguntas breves, junto con una puerta de seguridad que filtra cada acción antes de ejecutarla. Requiere macOS 14 o superior sobre Apple silicon; Windows y Linux están en vista previa.

La relevancia actual radica en que ejemplifica el patrón de agentes de escritorio multimodales con control de riesgos, un área emergente en la que la interfaz natural (voz más pantalla) sustituye a la interacción tradicional. El repositorio de Hugging Face no contiene pesos ni artefactos de modelo: el tamaño declarado es de 0,0 GB y no consta pipeline, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: aplicación de agente de escritorio (orquestador planificador + decisor + puerta de seguridad + ejecutor) |
| Parametros totales | No disponible (no aplica; no se publican pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo externo configurado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (según el badge de la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | No disponible (no hay pesos en el repositorio) |

## Arquitectura y entrenamiento

Freefall no entrena un modelo propio. Su arquitectura es un pipeline de agente compuesto por cuatro componentes: un flujo de pantalla con control de cambios y marcas de tiempo, transcripciones parciales de voz, un modelo planificador que emite una orden por línea, un modelo de decisión rápido que responde a preguntas del tipo "¿es para mí?", "¿he terminado?" o "¿es arriesgado?", y una puerta de seguridad basada en reglas, evaluación de riesgo y confirmación. Cada línea generada por el planificador pasa por la puerta antes de llegar al ejecutor, que controla ratón y teclado en el Mac, tras lo cual vuelven a fluir fotogramas frescos al sistema.

El control del usuario es explícito: pulsar Escape dos veces detiene todo, y tocar el ratón o el teclado pausa la ejecución. La aplicación arranca su propio "cerebro" en Python (3.11 o superior o `uv`) dentro de un entorno `.venv`, y ofrece un modo de demostración con un proveedor `fake:demo` que no requiere clave ni red. No se han publicado datos de entrenamiento, número de tokens ni técnicas de ajuste como RLHF o DPO, porque no existe un modelo entrenado asociado.

## Capacidades

- Control de escritorio mediante voz y pantalla: el agente interpreta lo que el usuario dice y ve lo que hay en pantalla para decidir dónde hacer clic.
- Planificación en streaming: el planificador escribe una orden por línea y cada línea se envía al ejecutor en cuanto se produce, sin esperar a que termine la respuesta completa.
- Enrutado de decisiones a un modelo rápido: las preguntas breves de juicio se delegan a un modelo de decisión ligero para que el modelo grande solo planifique.
- Puerta de seguridad con reglas, evaluación de riesgo y confirmación antes de ejecutar acciones.
- Soporte de múltiples proveedores: OpenAI, Anthropic, Google Gemini, OpenRouter y modelos locales.
- Modo de simulación (dry run): planifica pasos sobre la pantalla real y muestra dónde actuaría sin hacer clic.
- Modo demo sin clave ni red mediante el proveedor `fake:demo`.
- Herramientas de diagnóstico: `freefall doctor` informa de lo que falta y cómo arreglarlo; `freefall doctor --ping` comprueba el acceso a cada proveedor.
- Interrupción y pausa por parte del usuario mediante Escape doble o interacción con ratón y teclado.
- Capacidades multilingües: no disponibles (no se documentan).

## Casos de uso

- Automatización de tareas repetitivas en macOS: el usuario dicta una instrucción ("abre el informe y exporta a PDF") y el agente planifica los pasos, localiza los controles en pantalla y los ejecuta, con la puerta de seguridad validando cada acción antes de que toque el ratón o el teclado.
- Asistencia para personas con movilidad reducida: la combinación de voz y visión de pantalla permite operar aplicaciones sin usar las manos, pausando la ejecución con solo tocar el teclado.
- Evaluación de agentes de escritorio en investigación: el modo dry run permite estudiar la planificación del modelo sobre pantallas reales sin riesgo de efectos secundarios, útil para medir precisión de localización de controles.
- Integración de modelos locales en flujos de privacidad: al admitir un modelo ejecutado en la propia máquina, el agente puede operar sobre documentos sensibles sin enviar capturas a servicios externos.
- Prototipado de pipelines de agentes con dos niveles: el patrón planificador grande más decisor rápido sirve como referencia para diseñar sistemas donde las decisiones frecuentes no consuman el presupuesto del modelo principal.
- Verificación de proveedores en CI: `freefall doctor --ping` y `--ping-spec` permiten comprobar en integración continua que las claves y los identificadores de modelo configurados responden correctamente.
- Formación y demos sin coste: el proveedor `fake:demo` y `make demo` permiten mostrar el funcionamiento del agente en presentaciones sin clave de API ni conexión de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: macOS 14 o superior sobre Apple silicon; los Mac con Intel no están soportados. Windows (MSI sin firmar) y Linux (AppImage) están en vista previa.
- VRAM estimada para inferencia: no disponible; al no incluir pesos, el consumo depende del modelo externo o local que se configure.
- GPU recomendadas: no disponible. Para el modelo local opcional, la model card no especifica requisitos de GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: aplicación de escritorio `Freefall.app` (DMG o instalador de una línea), ejecución desde el código fuente con `make app`, y uso por terminal con `freefall run`, `make demo` y `make doctor`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La arquitectura está diseñada para reducir latencia percibida enviando cada línea del planificador al ejecutor en cuanto se escribe, y delegando juicios rápidos a un modelo de decisión ligero.

## Comparativa con modelos similares

No disponible. Freefall es una aplicación de agente de escritorio y no un modelo de lenguaje con pesos publicados, por lo que no existe una comparación directa en parámetros, contexto o benchmarks. Como referencia cualitativa de la categoría de agentes de escritorio controlados por voz, cabría citar asistentes integrados en sistemas operativos y frameworks de agentes multimodales, pero no se dispone de datos verificables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: el repositorio de Hugging Face no contiene pesos, pipeline, licencia declarada en metadatos ni idiomas; quien busque un modelo para descargar no lo encontrará aquí.
- La licencia MIT aparece únicamente en el badge de la model card; el campo de licencia de Hugging Face figura como no disponible, por lo que conviene verificar el archivo `LICENSE` del repositorio antes de un uso comercial.
- La aplicación no está firmada con Apple Developer ID: la primera apertura del DMG requiere autorizar manualmente en Ajustes del sistema, salvo que se use el instalador de una línea, que verifica el SHA-256 y retira la cuarentena.
- Requiere macOS 14 o superior en Apple silicon; los Mac con Intel no están soportados y Windows y Linux están en vista previa, con el MSI de Windows sin firmar.
- El agente envía capturas de pantalla y audio a un proveedor externo salvo que se configure un modelo local; la model card indica que la aplicación explica qué se envía y a quién durante la configuración inicial.
- Riesgo de acciones erróneas sobre el escritorio: aunque existe una puerta de seguridad con reglas, evaluación de riesgo y confirmación, el ejecutor controla ratón y teclado reales, por lo que se recomienda probar primero en modo dry run.
- `freefall doctor --ping` realiza peticiones reales a los proveedores configurados y puede generar cargos.
- Una respuesta de ping sin texto en 20 tokens se considera no concluyente sobre el acceso al modelo y aparece como comprobación fallida.
- Homebrew no está publicado todavía; la instalación se realiza mediante el instalador de una línea o el DMG.
- No se documentan sesgos, idiomas soportados ni límites de contexto propios, ya que dependen íntegramente del modelo externo elegido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jvsb21/freefall
- Repositorio en GitHub: https://github.com/walidboulanouar/freefall
- Página de releases (DMG, MSI, AppImage): https://github.com/walidboulanouar/freefall/releases
- Instalador de una línea: https://walidboulanouar.github.io/freefall/install.sh
- Flujo de CI: https://github.com/walidboulanouar/freefall/actions/workflows/ci.yml
- Patrocinador mencionado en la model card: https://looot.ai/ y https://github.com/loootai/looot
