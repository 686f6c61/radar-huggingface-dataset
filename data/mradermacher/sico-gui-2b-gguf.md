# mradermacher/Sico-GUI-2B-GGUF

## Resumen

Sico-GUI-2B-GGUF es la versión cuantizada en formato GGUF del modelo microsoft/Sico-GUI-2B, un modelo vision-language de 1.881.825.088 parámetros (aproximadamente 2B) orientado a la interacción con interfaces gráficas. El modelo está diseñado para actuar como agente de interfaz de usuario, es decir, interpretar capturas de pantalla y decidir acciones sobre elementos de la GUI, con especial énfasis en entornos móviles Android y casos de uso de tipo computer-use. La cuantización la ha realizado mradermacher, un conocido empaquetador de pesos GGUF para la comunidad de llama.cpp.

El modelo base lo desarrolla Microsoft y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas. Su tamaño compacto (2B parámetros) lo hace viable en hardware de consumo, algo relevante para agentes de GUI que a menudo necesitan ejecutarse localmente por motivos de privacidad o latencia. Esta versión GGUF incluye tanto los pesos del modelo de lenguaje como el proyector multimodal (mmproj) necesario para procesar imágenes.

La relevancia de esta ficha radica en que los agentes de GUI son una categoría emergente: modelos que no solo generan texto, sino que perciben pantallas y emiten acciones estructuradas. Sico-GUI-2B se posiciona como una alternativa ligera frente a modelos mucho mayores, sacrificando capacidad general por eficiencia en la tarea específica de control de interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (detalles no disponibles) |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal vision-language. Se trata de un modelo de aproximadamente 2B parámetros que combina un codificador visual con un modelo de lenguaje para procesar capturas de pantalla junto con instrucciones en lenguaje natural y producir acciones sobre la GUI. El repositorio GGUF incluye un fichero mmproj separado que contiene el proyector multimodal necesario para la inferencia con llama.cpp.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card del repositorio cuantizado se limita a describir el proceso de cuantización y los ficheros generados, sin aportar información sobre el entrenamiento del modelo original.

## Capacidades

- Percepción visual de interfaces gráficas: procesa capturas de pantalla para identificar elementos de UI.
- Generación de acciones de agente sobre GUI: emite comandos estructurados para interactuar con elementos de pantalla.
- Soporte de computer-use: orientado a la automatización de tareas en entornos de escritorio y móviles.
- Agente móvil Android: entrenado o adaptado específicamente para interfaces de aplicaciones Android.
- Procesamiento multimodal: combina entrada de imagen (captura) y texto (instrucción) mediante el proyector mmproj.
- Razonamiento multi-paso orientado a tareas de agente (según los tags del modelo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la metadata.
- Modo thinking: no disponible.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede interpretar capturas de pantalla de la app bajo prueba y emitir acciones para navegar por flujos, integrándose en pipelines de QA para pruebas de regresión visual y funcional.
- Agentes de accesibilidad: asistir a usuarios con dificultades motoras traduciendo instrucciones en lenguaje natural en acciones concretas sobre la interfaz del dispositivo, aprovechando su naturaleza de agente GUI ligero.
- RPA (automatización robótica de procesos) móvil: sustituir scripts frágiles basados en coordenadas por un agente que comprende la semántica de la pantalla y se adapta a cambios de layout.
- Asistente de soporte remoto: generar instrucciones paso a paso o ejecutar acciones guiadas sobre el dispositivo del usuario, con la ventaja de ejecutarse localmente por su tamaño reducido.
- Extracción de datos de interfaces: navegar por pantallas de aplicaciones para recopilar información estructurada visible en la UI, útil en tareas de scraping controlado y monitorización.
- Prototipado de agentes de escritorio: servir como modelo base económico para experimentar con arquitecturas de computer-use antes de escalar a modelos mayores, gracias a su licencia MIT y su bajo requisito de hardware.
- Despliegue en dispositivos de borde: al caber en cuantizaciones de ~1-2 GB, puede ejecutarse en móviles o mini-PC para agentes de GUI con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,1 GB (Q2_K) y ~3,9 GB (f16) para los pesos del modelo, más ~0,5-0,8 GB del proyector mmproj.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6-8 GB o más, incluso en cuantizaciones altas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj (LM Studio, entre otros). El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sico-GUI-2B (este) | ~2B | no disponible | MIT | GGUF, safetensors | Agente GUI móvil, multimodal |
| Modelos de computer-use de mayor tamano (p. ej. familias de 7B+) | 7B+ | variable | variable | variable | Mayor capacidad general pero más requisitos de hardware; datos concretos no disponibles |
| Modelos de agente GUI especializados de otros proveedores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Especialización estrecha: está optimizado para tareas de agente GUI; su rendimiento en tareas generales de lenguaje probablemente sea limitado frente a modelos de propósito general del mismo tamaño.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones o descripciones de pantalla incorrectas, lo que en un agente GUI puede provocar interacciones erróneas.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre interfaces y datos en inglés puede tener peor desempeño en UIs localizadas.
- Contexto: se desconoce la longitud de contexto, lo que impide garantizar el manejo de conversaciones o historiales largos.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las condiciones de los componentes del modelo base (microsoft/Sico-GUI-2B) y de los datasets de entrenamiento originales.
- Producción: la cuantización introduce pérdida de calidad respecto al modelo original; para tareas críticas se recomienda validar con cuantizaciones altas (Q6_K, Q8_0) o el modelo en safetensors.
- Fecha de creación del repositorio en 2026: conviene verificar la vigencia y el mantenimiento del modelo antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sico-GUI-2B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Sico-GUI-2B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
