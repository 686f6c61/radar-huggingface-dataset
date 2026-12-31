# amayuelas/Qwen3.5-4B-MatRL-MT-SFT-Argon

## Resumen

Qwen3.5-4B-MatRL-MT-SFT-Argon es un ajuste fino por supervisión (SFT) de Qwen/Qwen3.5-4B, publicado por el usuario amayuelas, especializado en descubrimiento de estructuras cristalinas mediante un agente que invoca herramientas. El modelo aprende a operar el entorno MatRL, un espacio de búsqueda de materiales donde el agente recupera materiales, propone estructuras, sustituye elementos, evalúa estabilidad, predice propiedades y finalmente envía una propuesta.

El entrenamiento se realizó sobre 1.312 episodios multi-turno de uso de herramientas generados con Gemini 4 Argon en el entorno `matrl-multiturn`. El modelo base tiene 4.539.265.536 parámetros y el ajuste se hizo con una ventana de contexto de 32.768 tokens, en 492 pasos (3 épocas) y con pérdida únicamente sobre los tokens del asistente.

Su relevancia radica en que demuestra que un modelo de ~4,5B parámetros puede ejecutar flujos agénticos multi-turno con razonamiento conservado entre llamadas a herramientas, obteniendo tasas de envío de propuestas del 89,8 % en dominio y 90,5 % fuera de dominio, frente al 32,6 % / 31,1 % del modelo base. Es la variante SFT de la familia Argon; el autor publica además una versión continuada con RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (clase Qwen3.5, con canal nativo de razonamiento y procesador de imagen/video incluido en la configuracion); detalles internos de capas y atencion no disponibles |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ/INT4 no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante SFT sobre trazas agénticas de múltiples turnos. La configuración de entrenamiento indicada por el autor es: 1.312 episodios, pérdida calculada solo sobre tokens del asistente, 492 pasos equivalentes a 3 épocas con batch size 8, optimizador AdamW con learning rate constante de 2e-5, contexto de 32.768 tokens y entrenador `prime-rl`. De los 1.312 episodios, 65 agotaron los turnos sin enviar propuesta; se truncaron tras su mejor evaluación y se les añadió una llamada final a `submit`.

Una innovación operativa relevante es que el razonamiento se mantiene en el canal nativo de pensamiento y se conserva a través de las llamadas a herramientas; desactivar el modo de pensamiento (`enable_thinking=false`) elimina ese comportamiento. El agente dispone de hasta 10 turnos y 8 evaluaciones de estabilidad por episodio, con acceso a las herramientas `retrieve_materials`, `propose_structure`, `substitute_element`, `check_novelty`, `evaluate_structure`, `predict_band_gap`, `calculate_bulk_modulus` y `submit`. Sin estas herramientas el modelo no está pensado para ser útil.

## Capacidades

- Generación de texto orientada a conversación y razonamiento multi-turno.
- Uso de herramientas (tool calling / function calling) con un conjunto específico de 8 funciones del entorno MatRL.
- Ejecución de agentes de varios pasos: búsqueda iterativa, evaluación de candidatos y presentación final mediante `submit`.
- Razonamiento explícito en canal de pensamiento nativo, preservado entre llamadas a herramientas.
- Dominio científico aplicado: descubrimiento de estructuras cristalinas, propuesta de composiciones, evaluación de novedad y de estabilidad, y predicción de propiedades (band gap, módulo de volumen) a través de modelos sustitutos.
- Gestión de contexto largo: entrenado con hasta 32.768 tokens, suficiente para acumular resultados de decenas de evaluaciones por episodio.
- Capacidades multilingües: no disponible (el autor no documenta idiomas soportados).
- Capacidades de visión: la configuración incluye procesador de imagen/video por requisito de la clase de modelo en vLLM, pero el uso documentado es solo de texto.

## Casos de uso

- Descubrimiento de candidatos cristalinos: el agente propone estructuras, comprueba novedad con `check_novelty` y descarta las ya conocidas antes de invertir evaluaciones, lo que reduce el coste de búsqueda frente a un muestreo ciego.
- Búsqueda de materiales estables con modelos sustitutos: encadena `evaluate_structure` sobre cada candidato y selecciona los de menor entalpía de formación respecto a la envolvente de Materials Project; adecuado porque el modelo fue entrenado específicamente para cerrar búsquedas con un `submit`.
- Predicción temprana de propiedades: utiliza `predict_band_gap` y `calculate_bulk_modulus` para filtrar composiciones candidatas antes de una validación costosa, útil en etapas de cribado de pipelines de materiales.
- Investigación asistida por agente con evaluación reproductible: puede integrarse en el entorno `matrl-multiturn` para generar trazas comparables entre modelos, dado que el autor publica métricas por episodio y condiciones de relajación fijas (hasta 500 pasos, fmax 0,02).
- Generación de datos de dominio científico: las trazas del modelo sirven como datos de entrenamiento o como línea base para etapas de RL posteriores, como demuestra la versión SFT+RL publicada por el mismo autor.
- Evaluación de estrategias de reasoning con herramientas: el canal de pensamiento preservado entre llamadas permite estudiar cómo el razonamiento previo condiciona la siguiente acción del agente.
- Prototipado en entornos con un único modelo pequeño: al ser un modelo de ~4,5B puede desplegarse con cuantización en una GPU de gama alta de consumo para experimentos de búsqueda con presupuestos limitados de turnos.

## Benchmarks y rendimiento

Tasa S.U.N. (estable, única, novedosa) en %, expresada como en dominio / fuera de dominio. Las composiciones en dominio provienen del split de validación de MP-20 y las fuera de dominio de WBM; 100 prompts × 8 episodios = 800 por tarea. Las estructuras se relajan hasta 500 pasos (fmax 0,02) y se puntúan frente a la envolvente de Materials Project. "Consensus" exige que tanto Orb-v3 como eSEN consideren estable la estructura.

| Modelo | Enviado | Consensus, E_hull ≤ 0 | Consensus, E_hull < 0,1 | eSEN, E_hull ≤ 0 | eSEN, E_hull < 0,1 |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-4B (base) | 32,6 / 31,1 | 0,0 / 0,1 | 1,6 / 1,2 | 0,6 / 0,2 | 2,9 / 1,9 |
| SFT (datos Gemini 3.1 Pro) | 94,0 / 95,2 | 2,0 / 3,6 | 11,4 / 11,5 | 3,0 / 4,2 | 15,4 / 14,2 |
| SFT + RL (datos 3.1 Pro) | 99,4 / 99,8 | 2,8 / 5,4 | 20,5 / 20,1 | 3,9 / 6,9 | 24,4 / 23,0 |
| **SFT, datos Argon (este modelo)** | **89,8 / 90,5** | **4,1 / 6,1** | **23,5 / 20,5** | **4,9 / 7,1** | **27,1 / 23,9** |
| SFT + RL, datos Argon | 94,1 / 95,6 | 4,4 / 7,1 | 25,9 / 25,0 | 5,1 / 8,1 | 29,5 / 27,9 |

Con respecto al modelo base, la variante SFT con datos Argon casi triplica la tasa de envío (89,8 % frente a 32,6 % en dominio) y multiplica por más de 5 la proporción de estructuras consensuadas con E_hull < 0,1 (23,5 % frente a 1,6 %). Frente a la variante SFT entrenada con datos de Gemini 3.1 Pro, envía menos propuestas (89,8 % frente a 94,0 %) pero obtiene más estructuras estables: 23,5 % frente a 11,4 % con consensus y E_hull < 0,1. Nota del autor: Orb-v3 formó parte del bono de RL del modelo Argon con RL, por lo que en ese modelo solo las columnas eSEN son estrictamente fuera de muestra; en el resto, ambos evaluadores lo son.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 9,1 GB solo de pesos (tamaño del repositorio), más caché KV para 32.768 tokens; con el contexto completo se requiere holgadamente una GPU de 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio con el contexto máximo; RTX 4090/A6000 (24 GB) permiten inferencia en bf16 con contexto reducido.
- GPU de consumo: cabe en RTX 4090 en bf16 con ventanas de contexto moderadas; en GPUs de 16 GB o menos será necesario cuantizar (no hay cuantizaciones oficiales publicadas por el autor).
- Despliegue: vLLM es la vía documentada por el autor, con `--max-model-len 32768 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`. La librería es transformers; no se documentan recetas para llama.cpp, Ollama ni TGI.
- Nota de configuración: los procesadores de imagen/video deben estar presentes en la configuración porque vLLM los exige para esta clase de modelo, incluso en servicio solo de texto.
- Latencia y throughput: no disponible (no se publican mediciones).
- Requisito funcional: el modelo necesita el system prompt y las herramientas de `matrl-multiturn`; sin ellos su comportamiento no está garantizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (consensus, E_hull < 0,1, en dom. / fuera dom.) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen3.5-4B (base) | ~4,54B | 32.768 en esta evaluacion | 1,6 / 1,2 | apache-2.0 (heredada) | Hugging Face |
| Qwen3.5-4B-MatRL-MT-SFT (datos Gemini 3.1 Pro) | ~4,54B | 32.768 | 11,4 / 11,5 | apache-2.0 | Hugging Face |
| **Qwen3.5-4B-MatRL-MT-SFT-Argon** | ~4,54B | 32.768 | 23,5 / 20,5 | apache-2.0 | Hugging Face |
| Qwen3.5-4B-MatRL-MT-RL-Argon | ~4,54B | 32.768 | 25,9 / 25,0 | apache-2.0 | Hugging Face |

Frente a SFT+RL con datos Argon, este modelo presenta tasas de envío similares (89,8 % frente a 94,1 %) y algo menos de estabilidad (23,5 % frente a 25,9 %), pero con la ventaja de que ninguno de los dos evaluadores formó parte de su señal de entrenamiento, lo que hace sus cifras más limpias como línea base. No se dispone de comparaciones con modelos de otros tamaños en la información proporcionada.

## Limitaciones y advertencias

- La estabilidad se calcula con potenciales interatómicos aprendidos por máquina, no con DFT: los resultados deben tratarse como candidatos a verificar, no como materiales confirmados.
- Las predicciones de propiedades durante el episodio provienen de modelos sustitutos (band gap, módulo de volumen), con el error asociado de esos estimadores.
- Entrenado únicamente con celdas de como máximo 20 átomos; no se espera buen comportamiento en estructuras de mayor tamaño.
- Sesgos conocidos: no disponibles (el autor no documenta análisis de sesgos, idiomas ni composición lingüística del dataset de SFT).
- Riesgo de alucinación: el modelo puede invocar herramientas con argumentos no válidos o proponer composiciones sin respaldo; el entrenamiento filtra el éxito por la evaluación de estabilidad, pero no elimina este riesgo.
- Dependencia fuerte del entorno: sin el system prompt y las herramientas de `matrl-multiturn`, o con `enable_thinking=false`, el comportamiento esperado se degrada; el autor no espera utilidad fuera de ese contexto.
- Licencia apache-2.0: permite uso comercial y modificación con atribución, pero el modelo hereda las condiciones del modelo base Qwen/Qwen3.5-4B y el autor no publica un análisis de riesgos de uso fuera de materiales.
- Uso en producción: el autor advierte que las salidas son candidatos; cualquier aplicación requiere validación posterior con DFT o métodos de alta fidelidad antes de decisiones experimentales.
- Modelo muy reciente y sin tracción en el Hub (0 descargas, 0 likes en el momento de la consulta): no hay evidencia de comunidad ni de reproducibilidad independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-SFT-Argon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante SFT con datos Gemini 3.1 Pro: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-SFT
- Variante SFT + RL con datos Gemini 3.1 Pro: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-RL
- Variante SFT + RL con datos Argon: https://huggingface.co/amayuelas/Qwen3.5-4B-MatRL-MT-RL-Argon
- Entorno MatRL: https://github.com/amayuelas/mat-rl
- Entrenador prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
