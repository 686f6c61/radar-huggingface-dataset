# ambitionmagician/drbrentallenjensen-perfumery

## Resumen

drbrentallenjensen-perfumery es un ajuste fino tipo LoRA de SmolLM2-1.7B (HuggingFaceTB, Apache 2.0) especializado en perfumeria clasica del siglo XIX, publicado por Dr. Brent Allen Jensen (Radical Blueprinting Research). El modelo se ha fusionado y cuantizado a GGUF Q4_K_M en un unico archivo de 1,055,608,896 bytes (aproximadamente 1 GB), pensado para ejecutarse en hardware modesto con llama.cpp o Ollama.

El problema que aborda es acotado: responder preguntas sobre ingredientes, metodos y formulaciones de perfumeria historica extrayendo conocimiento de dos tratados de dominio publico (Piesse, 1857; Askinson, 1892). Segun la model card, el ajuste se realizo con 300 pasos sobre 328 pares pregunta-respuesta verificados manualmente (279 de entrenamiento, 49 de validacion) en una NVIDIA Jetson Orin Nano, con una marca de calidad medida en un examen sellado de 50 preguntas: F1 global de 0.3171 frente a 0.2488 del modelo base, una mejora de +0.0684.

Su relevancia es metodologica mas que de capacidad bruta: demuestra un flujo completo de especializacion de un modelo pequeno (1.700 millones de parametros) con un dataset muy reducido, auditoria de fuga de datos contra un examen sellado y publicacion de resultados por checkpoint, todo reproducible en hardware de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-1.7B) con adaptador LoRA (r=8, alpha=16, proyecciones q+v) fusionado y cuantizado a GGUF |
| Parametros totales | Aproximadamente 1.700 millones (heredados de SmolLM2-1.7B; el recuento del repo figura como no verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende de la configuracion de SmolLM2-1.7B) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado: 1.055.608.896 bytes, sha256 7319b45d44951e416d7727dfbdc05e5fca26707e19e358b7301c5800c84fdc82) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien hay derivados LoRA del base en el espacio de trabajo del autor, no publicados como pesos independientes en este repo) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1.700 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 8 y alpha 16 limitado a las proyecciones de query y value, que posteriormente se fusiona con los pesos base y se cuantiza a Q4_K_M en formato GGUF. No hay cambios de arquitectura adicionales documentados (sin atencion lineal, sin decodificacion especulativa, sin capas SSM).

El entrenamiento consiste en 300 pasos ejecutados en una NVIDIA Jetson Orin Nano sobre 328 pares pregunta-respuesta revisados manualmente, extraidos de dos obras de dominio publico: *The Art of Perfumery* de G. W. Septimus Piesse (1857) y *Perfumes and Their Preparation* de George William Askinson (1892). El reparto es de 279 pares de entrenamiento (149 de Askinson, 130 de Piesse) y 49 de validacion (29 de Askinson, 20 de Piesse). Se realizo una auditoria de fuga contra el examen sellado con cero solapamiento en identificadores, preguntas exactas y preguntas normalizadas. No se documenta uso de RLHF, DPO ni datos adicionales. El checkpoint publicado (ckpt-00275) se selecciono por su puntuacion en el examen sellado; el checkpoint final (paso 300) obtenia 0.3125 y no se publico.

## Capacidades

- Generacion de texto en ingles orientada a preguntas y respuestas sobre perfumeria clasica del siglo XIX.
- Conocimiento de ingredientes, metodos y formulaciones historicas extraido de Piesse (1857) y Askinson (1892).
- Respuestas concisas aptas para ejecucion local de baja latencia gracias a la cuantizacion Q4_K_M.
- Hereda del base la generacion de texto general basica, aunque el ajuste estrecha deliberadamente el dominio.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta thinking mode, vision ni audio.
- Capacidad multilingue: solo ingles; no hay evaluacion en otros idiomas.

## Casos de uso

- Consultas de historia de la perfumeria: preguntar por ingredientes, proporciones o metodos descritos en los tratados de Piesse y Askinson y obtener respuestas ancladas en esas fuentes, con la ventaja de una ventana de contexto y un modelo pequeno que cabe en un portatil.
- Motor de FAQ tematico: montar un asistente simple de preguntas frecuentes sobre perfumeria historica en una tienda, museo o blog, desplegado con Ollama o llama.cpp en una CPU moderna.
- Apoyo a estudio e investigacion: usar el modelo como tutor de consulta rapida para estudiantes o aficionados que leen los tratados originales y quieren contrastar terminologia o procedimientos de epoca.
- Prototipado de especializacion de modelos: servir como ejemplo reproducible de pipeline LoRA + fusion + GGUF para equipos que quieren replicar el metodo con sus propios datasets pequenos y auditorias de fuga.
- Demostracion de inferencia en el borde: ejecutarlo en dispositivos tipo Jetson o Raspberry Pi para validar casos de despliegue con menos de 1 GB de pesos y sin GPU dedicada.
- Generacion de contenido editorial historico: redactar fichas o resumenes de ingredientes y formulaciones de epoca para publicaciones divulgativas, siempre con revision humana y etiquetado claro de su caracter historico.
- Base para nuevos ajustes de nicho: reutilizar el LoRA o el GGUF como punto de partida para dominios adyacentes (historia de la cosmetica, botanica aplicada) con datasets igualmente reducidos.

## Benchmarks y rendimiento

Examen sellado de 50 preguntas (25 por libro), generadas a partir de pasajes de reserva no usados en entrenamiento, evaluadas con F1 sobre conjuntos de tokens (estandar del autor). La barra de publicacion era base + 0.05 y que ningun libro quedase por debajo de su puntuacion base.

| Modelo | F1 global | Askinson | Piesse |
|---|---|---|---|
| Base (SmolLM2-1.7B) | 0.2488 | 0.2081 | 0.2894 |
| Este modelo (ckpt-00275) | 0.3171 | 0.2509 | 0.3834 |
| Diferencia | +0.0684 | +0.0428 | +0.0940 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB con Q4_K_M, en funcion del contexto configurado y del runner (los pesos ocupan 1.055.608.896 bytes).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas de consumo como GTX 1050 Ti, RTX 3050, RTX 4060 o integradas con memoria compartida son suficientes. GPU de datacenter como A100 o H100 no aportan ventaja practica a este tamano.
- Cabe en GPU de consumo actuales; tambien se ejecuta en CPU y en placas como NVIDIA Jetson Orin Nano, hardware usado por el autor para el entrenamiento.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-perfumery`), cualquier runner compatible con llama.cpp (llama-cli, llama-server, LM Studio, koboldcpp), y entornos con backend GGUF de vLLM o TGI si se necesita servidor HTTP.
- Latencia y throughput: no se han publicado cifras concretas; la model card afirma respuestas en segundos en hardware ordinario con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-perfumery | ~1.700 M (GGUF Q4_K_M) | No disponible | Especialista en perfumeria historica (LoRA sobre SmolLM2) | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| SmolLM2-1.7B (base) | 1.700 M | No disponible | Modelo general pequeno | Apache 2.0 | Hugging Face, amplia tooling |
| SmolLM2-1.7B-Instruct | 1.700 M | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-1.5B | 1.540 M | Configuracion de referencia no verificada aqui | Modelo general multilingue | Apache 2.0 | Hugging Face, Ollama, vLLM |

No hay otros modelos especializados en perfumeria identificables en la informacion proporcionada; la comparacion debe entenderse como referencia frente a modelos generales del mismo orden de tamano, no frente a competidores de nicho.

## Limitaciones y advertencias

- Conocimiento estrictamente historico: el modelo se entrena solo con textos de 1857 y 1892 y sus respuestas reflejan practicas, ingredientes y suposiciones de epoca.
- Las formulaciones historicas pueden no cumplir normativa cosmética o de seguridad actual. No debe usarse como asesoramiento de produccion cosmética; el propio autor lo advierte de forma explicita.
- Fuera del dominio de perfumeria clasica, el rendimiento sera el del base y previsiblemente peor, porque el ajuste estrecha el modelo.
- Dataset de entrenamiento muy pequeno (328 pares) y solo 300 pasos; el espacio de conocimiento cubierto es reducido y puede no generalizar a otras fuentes de perfumeria.
- Riesgo de alucinacion heredado de un modelo de 1.700 M de parametros, no mitigado con RLHF ni con datos adicionales.
- Idioma unico: ingles. No hay evaluacion ni soporte declarado para castellano.
- Longitud de contexto no documentada en la informacion disponible; verificar en la configuracion base antes de usarlo con prompts largos.
- Metricas reportadas solo con F1 por conjuntos de tokens por el propio autor, sin benchmarks estandar ni evaluacion independiente.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el contenido generado sobre formulas de epoca sigue siendo responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-perfumery
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Ollama: `ollama run ambitionmagician/drbrentallenjensen-perfumery`
- Fuentes de entrenamiento (dominio publico): *The Art of Perfumery* (G. W. Septimus Piesse, 1857) y *Perfumes and Their Preparation* (George William Askinson, 1892)
- Repositorio del autor (Radical Blueprinting Research): no disponible en la informacion proporcionada
