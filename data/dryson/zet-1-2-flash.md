# dryson/zet-1.2-flash

## Resumen

zet-1.2-flash es un modelo de generacion de codigo desarrollado por el usuario dryson y publicado en Hugging Face. Se presenta como un asistente de programacion compacto afinado especificamente para escribir codigo que reutilice librerias establecidas en lugar de implementar soluciones desde cero, con un foco particular en la generacion de escenas 3D standalone en HTML usando el modulo ES core de Three.js. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers.

El modelo se ha entrenado mediante QLoRA de 4 bits (rank 32, alpha 64, dropout 0.05) sobre un corpus de instrucciones de 60 GB denominado dryson/zet-1-data-v5, con solo 150 pasos de optimizacion en una unica GPU NVIDIA T4. El nombre del modelo base no se publica en la model card, lo que limita la trazabilidad de sus origenes y capacidades heredadas. El repositorio ocupa 0.4 GB, lo que sugiere un modelo de parametros reducidos, aunque el dato exacto no esta disponible.

La relevancia de este modelo es acotada y experimental: su proposito declarado es generar un unico archivo HTML autocontenido con Three.js como unica dependencia 3D, controles de orbita implementados inline con eventos de puntero y respuestas concisas orientadas a codigo. Se distribuye bajo una licencia no comercial (webAI Non-Commercial License ver. 1.0), lo que restringe su uso a investigacion y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el uso de transformers y safetensors) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia de 1024 tokens) |
| Tipos de cuantizacion | no disponible (entrenado con QLoRA de 4 bits; pesos publicados en safetensors) |
| Idiomas soportados | ingles unicamente |
| Licencia | webAI Non-Commercial License ver. 1.0 (no comercial; incluye aviso upstream Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo ni el modelo base sobre el que se aplico el ajuste, indicando explicitamente que el nombre del modelo base no se publica. Por el uso de la libreria transformers y el formato safetensors, se trata presumiblemente de un transformer causal para generacion de texto, pero no hay confirmacion documentada. El ajuste se realizo con QLoRA de 4 bits, rango 32, alpha 64 y dropout 0.05, durante 150 pasos de optimizacion con batch 1 y acumulacion de gradientes de 4, tasa de aprendizaje 1e-4 con warmup y decaimiento coseno, longitud de secuencia de 1024 tokens y una unica GPU NVIDIA T4.

El corpus de entrenamiento es dryson/zet-1-data-v5, un conjunto de instrucciones de 60 GB en el que las respuestas son cortas y orientadas a codigo, y del que se elimino una checklist de ingenieria repetitiva presente en la version anterior (v4). La propia model card advierte que los datos se generaron expandiendo nueve plantillas semanticas sobre los 60 GB, por lo que la diversidad semantica real es limitada pese al volumen. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo orientada a la reutilizacion de librerias establecidas en lugar de implementaciones desde cero.
- Generacion de archivos HTML autocontenidos con escenas 3D basadas en el modulo ES core de Three.js.
- Implementacion inline de controles de orbita mediante eventos de puntero, sin importar addons.
- Respuestas concisas y centradas en codigo, segun el formato del corpus de entrenamiento.
- Soporte de plantilla de chat mediante apply_chat_template con roles system y user.
- Generacion de texto general (pipeline text-generation), aunque sin garantias documentadas de calidad fuera del dominio de codigo 3D.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue: no; el modelo es solo en ingles.

## Casos de uso

- Generacion de demos 3D standalone: el modelo produce un unico archivo HTML con Three.js como unica dependencia, listo para guardar como index.html y abrir en el navegador, lo que agiliza prototipos visuales rapidos.
- Prototipado de escenas WebGL para documentacion tecnica: util para crear ejemplos minimos de geometria, materiales e iluminacion sin configurar un entorno de build.
- Educacion en graficos 3D: sirve para generar ejemplos didacticos de Three.js con controles de camara implementados manualmente, utiles en cursos introductorios.
- Generacion de snippets de codigo concisos: su entrenamiento con respuestas cortas y code-first lo hace adecuado para autocompletar fragmentos pequenos en editores o notebooks.
- Pruebas de concepto de asistentes de codigo especializados: como modelo experimental, permite evaluar el enfoque library-first frente a generacion desde cero en tareas acotadas.
- Investigacion sobre ajuste QLoRA de bajo presupuesto: el modelo documenta un pipeline reproducible (150 pasos, una T4) que puede servir de referencia metodologica en experimentos academicos.
- Generacion de maquetas HTML interactivas para revision de diseno: escenas 3D simples que se pueden compartir como archivo unico sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que TerminalBench y DeepSWE no se ejecutaron, y no se aportan cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al desconocerse el numero de parametros; el repositorio de 0.4 GB sugiere un modelo pequeno que probablemente quepa en GPUs de consumo, pero es una inferencia no confirmada.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una unica NVIDIA T4, lo que indica que el ajuste cupo en 16 GB de VRAM con QLoRA de 4 bits.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no hay confirmacion documentada.
- Opciones de despliegue: transformers con AutoModelForCausalLM y device_map="auto"; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no se garantiza su uso en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica el modelo base ni ofrece comparaciones con alternativas, y la informacion proporcionada no permite establecer una comparativa fiable con otros modelos de generacion de codigo o de escenas Three.js.

## Limitaciones y advertencias

- Diversidad de datos limitada: el corpus de 60 GB se genero expandiendo solo nueve plantillas semanticas, lo que reduce la variedad real de los ejemplos.
- Entrenamiento muy corto: solo 150 pasos de optimizacion en una T4, lo que limita la profundidad del ajuste.
- Sin verificacion de ejecucion WebGL: las escenas 3D generadas requieren comprobacion manual en navegador; no se valido su ejecucion durante el entrenamiento.
- Solo ingles: no soporta otros idiomas, incluido el castellano.
- Modelo base no revelado: impide evaluar la procedencia de los pesos, los sesgos heredados y las obligaciones de licencia upstream.
- Licencia no comercial: la webAI Non-Commercial License ver. 1.0 restringe el uso a investigacion y educacion; no se permite uso comercial.
- Riesgo de alucinacion: sin evaluaciones publicadas, no puede descartarse la generacion de APIs inexistentes de Three.js o de codigo no funcional.
- Sin benchmarks: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Sesgos conocidos: no documentados, pero al ser solo en ingles y entrenado con plantillas, es probable un sesgo hacia el dominio 3D y el idioma ingles.
- Advertencia de produccion: por su naturaleza experimental, falta de evaluacion y licencia restrictiva, no es recomendable para entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1.2-flash
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v5
