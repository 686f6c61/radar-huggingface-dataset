# Grand011/Kitten-V1-12M-Instruct

## Resumen

Kitten-V1-12M-Instruct es un modelo de lenguaje conversacional de 11,84 millones de parametros desarrollado por el usuario Grand011 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata del checkpoint post-entrenado de la familia Kitten-V1-12M, orientado a chat multi-turno y razonamiento con etiquetas think, partiendo del modelo Base Kitten-V1-12M y entrenado desde cero sin modelos profesor externos.

El modelo emplea una arquitectura de transformer con profundidad elastica (elastic-depth) y mecanismo de bucle (looped transformer), que permite ejecutar la red con distintos numeros de capas efectivas (k=1 frente a k=4, es decir, 8 capas frente a 20 capas) para ajustar el coste computacional a la dificultad de la tarea. Incorpora decodificacion especulativa propia (self-speculative decoding) sin perdida, con una aceleracion de 1,82x respecto a k=4 y coincidencia bit exacta.

Su relevancia es fundamentalmente experimental: demuestra tecnicas de destilacion de profundidad (self-depth distillation) y decodificacion especulativa auto-generada en un modelo muy pequeno que cabe en cualquier GPU de consumo. La ventana de contexto es de solo 256 tokens, lo que limita su uso a conversaciones cortas y tareas acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad elastica y bucle (looped transformer, elastic-depth) |
| Parametros totales | 11.835.648 (11,84M) |
| Parametros activos | No aplica (no es MoE); profundidad efectiva variable k=1 (8 capas) a k=4 (20 capas) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No se documenta cuantizacion especifica en la informacion disponible; pesos en safetensors con dtype float32 en el ejemplo de uso |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

Kitten-V1-12M-Instruct se construye sobre un transformer de 11,84M de parametros con una innovacion central: profundidad elastica con bucle. La red puede ejecutarse con k=1 (8 capas efectivas) o k=4 (20 capas efectivas), de modo que un mismo conjunto de pesos resuelve problemas simples con menos computo y problemas complejos con mas. El post-entrenamiento se realizo en una sola pasada equilibrada de SFT (3.200 pasos, 48 minutos en una GTX 1660 SUPER), sin rechazo de peticiones, combinando conversaciones de un turno y multi-turno de smol-smoltalk, alpaca-cleaned y dolly-15k; problemas cortos reales de openai/gsm8k; aritmetica, algebra y logica con descomposicion posicional en etiquetas think; Python composicional; reproduccion de fluidez de FineWeb; y una fase de Self-Depth Distillation (k=4 hacia k=1 y k=2).

La destilacion de profundidad permite que los modos de profundidad reducida hereden parte de la calidad del modo k=4 sin coste adicional de inferencia. Adicionalmente, el modelo implementa decodificacion especulativa propia (metodo generate_self_speculative con gamma=4) que acelera la generacion de forma bit exacta respecto a k=4. No hay informacion sobre el numero total de tokens de entrenamiento del modelo base mas alla de las fuentes de dataset citadas.

## Capacidades

- Generacion de texto conversacional limpio y sin plantillas como "as an AI", con estilo de negativa ausente (refusal-free).
- Chat multi-turno con retencion de contexto corto (recuerdo de nombres y datos en la ventana de 256 tokens).
- Razonamiento aritmetico y algebraico simple mediante descomposicion posicional y etiquetas think.
- Resolucion de problemas de logica y comparacion (ordenaciones, "yesterday/tomorrow", algebra con variables).
- Generacion de codigo Python composicional sencillo (funciones como multiplicacion, minimo de dos numeros, desplazamiento).
- Profundidad elastica: seleccion de k=1 o k=4 segun la dificultad de la tarea.
- Decodificacion especulativa propia bit exacta (gamma=4) con tasa de aceptacion del 85,2%.
- Soporte multilingue limitado: solo ingles.
- No se documentan capacidades de vision, audio ni tool calling/function calling.

## Casos de uso

- Laboratorio de investigacion en destilacion de profundidad: el modelo sirve como banco de pruebas reproducible para estudiar como el modo k=4 mejora tareas de razonamiento frente a k=1 (66,7% frente a 61,3% en matematicas multi-paso no vistas).
- Prototipado rapido de chatbots cortos: para conversaciones de uno o dos turnos con contexto muy acotado, el modelo cabe en una GPU de consumo y genera respuestas limpias sin rechazos.
- Evaluacion de decodificacion especulativa: el metodo generate_self_speculative con gamma=4 permite medir aceleraciones bit exactas en un modelo pequeno sin infraestructura dedicada.
- Ensenanza de tecnicas de elastic-depth y looped transformers: el codigo y los pesos permiten inspeccionar como varian las capas efectivas (8 frente a 20) en un modelo de 11,84M de parametros.
- Generacion de funciones Python triviales en entornos docentes: para tareas composicionales sencillas (multiplicacion, minimo, desplazamiento) el modelo produce codigo correcto en el conjunto de pruebas del autor.
- Razonamiento aritmetico con formato think explicito: util para investigar adherencia al formato de razonamiento (55% a k=1 frente a 70% a k=4 en gsm8k real).
- Pruebas de estres OOD: el autor lo emplea para medir limites de almacenamiento factual con prompts 100% no vistos.

## Benchmarks y rendimiento

| Metrica | k=1 (8L) | k=4 (20L) | Notas |
|---|---:|---:|---|
| Perplejidad de validacion de chat (held-out) | 17,86 | 17,08 | Progresion monotona 17,86 -> 17,17 -> 17,09 -> 17,08 |
| Matematicas multi-paso no vistas (n=150) | 61,3% | 66,7% | Mejora de +5,4% con profundidad elastica; algebra 73,3%, compare 93,3% |
| Zero-shot 5-Bench (n=200) | 36,60% | 37,00% | PIQA 58,0%, WinoGrande 49,5%, ARC-E 28,0% |
| Decodificacion especulativa (gamma=4) | 39,1 tok/s | 26,7 tok/s | 1,82x frente a k=4 (14,6 tok/s), aceptacion 85,2%, bit_exact=True |
| GSM8K test real (n=60) | 0,0% | 1,7% | Adherencia al formato think sube de 55% a 70% con k=4 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,84M de parametros en float32 ocupa aproximadamente 47 MB de pesos; el modo k=4 (20 capas efectivas) es el mas costoso pero sigue siendo marginal.
- GPU recomendadas: la model card documenta el entrenamiento (SFT) en una GTX 1660 SUPER; para inferencia cualquier GPU con al menos 6 GB es suficiente, desde GTX 1650 o RTX 3060 hasta A100, H100 o RTX 4090.
- Cabe en cualquier GPU de consumo: incluso en modelos integrados o CPU, dado el reducido tamano.
- Opciones de despliegue: transformers con trust_remote_code=True (requerido por custom_code); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 39,1 tok/s a k=1 y 26,7 tok/s a k=4 en la decodificacion especulativa con gamma=4 (1,82x respecto a k=4 sin especulacion, 14,6 tok/s), segun los datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitten-V1-12M-Instruct | 11,84M | 256 tokens | en | Apache 2.0 | Hugging Face (Grand011/Kitten-V1-12M-Instruct) |
| Kitten-V1-12M-Base | 11,84M (misma familia) | no disponible en esta ficha | en | Apache 2.0 | Hugging Face (Grand011/Kitten-V1-12M-Base) |
| Otros modelos conversacionales de ~10M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto es de solo 256 tokens, insuficiente para conversaciones largas o documentos.
- Almacenamiento factual muy limitado (11,84M de parametros, cota aproximada de ~2 bits/parametro): la trivia de mundo abierto y las explicaciones cientificas alucinan abundantemente.
- En el conjunto de test real de GSM8K (n=60) el rendimiento es de 0,0% (k=1) y 1,7% (k=4), pese a la adherencia al formato think, por lo que no debe usarse para matematicas complejas de nivel escolar.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere trust_remote_code=True para cargar el modelo, lo que implica ejecutar codigo personalizado del repositorio; revisar el codigo antes de desplegarlo.
- No se documentan tool calling, function calling, vision, audio ni agentes multi-paso.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero no hay garantias de calidad para entornos de produccion.
- Modelo con 0 descargas y 1 like en el momento de la consulta; no hay validacion externa de la comunidad.
- No se han publicado detalles sobre cuantizaciones soportadas ni integraciones con frameworks de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Grand011/Kitten-V1-12M-Instruct
- Modelo base: https://huggingface.co/Grand011/Kitten-V1-12M-Base
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
