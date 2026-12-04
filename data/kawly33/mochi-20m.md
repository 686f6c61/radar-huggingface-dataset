# Kawly33/Mochi-20M

## Resumen

Mochi AI 20M es un modelo de lenguaje conversacional de muy reducido tamano (~22,9 millones de parametros) desarrollado por el usuario Kawly33. Se trata de un transformer decoder-only entrenado originalmente para la plataforma Scratch y posteriormente afinado, que destaca por una caracteristica poco habitual: su inferencia esta implementada en NumPy puro, sin dependencias de PyTorch ni de la libreria `transformers`. El modelo responde preguntas cortas y mantiene conversaciones simples, y emplea chain-of-thought escribiendo una breve linea de razonamiento delimitada por etiquetas think antes de dar la respuesta final.

El modelo es relevante no por su rendimiento absoluto, sino por su valor didactico: es un ejemplo completo y legible de un LLM funcional que se puede ejecutar en CPU con unicamente NumPy instalado. Con 12 capas, un tamano oculto de 384 y una ventana de contexto de solo 256 tokens, sus capacidades son deliberadamente limitadas y estan orientadas a temas cercanos a sus datos de entrenamiento.

La ficha actual corresponde al checkpoint `ftv5`, la quinta iteracion de afinado. El modelo se distribuye bajo licencia Apache 2.0, solo soporta ingles y su repositorio ocupa practicamente 0 GB, con pesos en float16 de aproximadamente 44 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm (RMSNorm), embeddings posicionales aprendidos |
| Parametros totales | ~22,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | float16 en almacenamiento, computo en float32 en inferencia |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (NumPy) |

Otras especificaciones: 12 capas, hidden size 384, 6 cabezas de atencion (dimension por cabeza 64), tamano feed-forward 1536 con activacion quick-GELU, vocabulario de 4096 tokens (merges estilo BPE con tokens de fallback por byte), embeddings de entrada y salida atados, escalado residual de 0,204124. Muestreo por defecto: temperatura 0,5, top-k 5, maximo 128 tokens nuevos.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con normalizacion previa mediante RMSNorm, embeddings posicionales aprendidos y proyecciones de atencion y feed-forward estandar. La innovacion principal no esta en la arquitectura sino en la implementacion: la inferencia se realiza en NumPy puro, lo que elimina la dependencia de frameworks de deep learning y permite ejecutar el modelo en cualquier entorno con Python y NumPy. Los pesos se almacenan en float16 (44 MB) pero se computan en float32 durante la inferencia para mayor estabilidad numerica.

Los datos de afinado fueron escritos desde cero por el autor con ayuda de Claude, sin utilizar datasets de terceros. El modelo parte de una version construida para Scratch (disponible en un proyecto publico de esa plataforma) y el checkpoint `ftv5` es la quinta iteracion de afinado. El entrenamiento incluye ejemplos con chain-of-thought: el modelo aprende a generar una linea de razonamiento breve delimitada por etiquetas think antes de la respuesta final. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional breve y respuestas a preguntas cortas.
- Chain-of-thought: genera una linea de razonamiento delimitada por etiquetas think antes de la respuesta final.
- Geografia basica: capitales, continentes, rios (por ejemplo, "cual es la capital de Japon").
- Problemas verbales simples y aritmetica elemental con razonamiento paso a paso.
- Ciencia basica y conocimiento general (por ejemplo, por que el cielo es azul).
- Preguntas de cultura general cuando estan cubiertas por sus datos de entrenamiento.
- Modo interactivo de chat y modo de linea de comandos con opciones de temperatura, top-k, semilla y maximo de tokens.
- Compatibilidad con el comportamiento de la version Scratch mediante la opcion `--scratch-compat` (convierte la entrada a minusculas).

No dispone de soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Aprendizaje y docencia sobre LLM: el modelo sirve como ejemplo completo y legible de un transformer funcional, con codigo de inferencia de pocas lineas que un estudiante puede leer y modificar para entender atencion, embeddings y muestreo.
- Experimentacion en entornos sin GPU ni frameworks pesados: al ejecutarse solo con NumPy en CPU, permite probar generacion de texto en entornos restringidos, contenedores minimos o sistemas embebidos donde instalar PyTorch no es viable.
- Demostraciones de chain-of-thought: util para ilustrar como un modelo pequeno puede estructurar razonamiento breve antes de responder, con ejemplos de geografia y aritmetica simple.
- Prototipado rapido de interfaces de chat: su modo interactivo y su API Python permiten montar un chatbot de juguete para pruebas de UX sin infraestructura de inferencia.
- Educacion en tokenizacion: el tokenizer BPE con vocabulario de 4096 tokens y fallback por byte es un caso practico para estudiar como se segmenta el texto y como funcionan los tokens de respaldo.
- Reproducibilidad de experimentos: las opciones `--seed`, `--temp` y `--topk` permiten fijar el muestreo y repetir resultados, util en talleres y ejercicios comparativos.
- Pruebas de integracion en pipelines ligeros: puede incrustarse como dependencia minima (solo NumPy) en scripts de validacion o demos que no requieran calidad de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la inferencia se ejecuta en CPU con NumPy. Los pesos ocupan aproximadamente 44 MB en float16 y el computo se realiza en float32.
- GPU recomendadas: no se requiere GPU. El modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU, aunque no esta optimizado para ellas al no usar frameworks de aceleracion.
- Opciones de despliegue: script propio `mochi_run_ftv5.py` con NumPy; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Mochi-20M (Kawly33) | ~22,9 M | 256 tokens | Apache 2.0 | Inferencia en NumPy puro, chain-of-thought, solo ingles |
| TinyLlama-1.1B | ~1,1 B | 2048 tokens | Apache 2.0 | Transformer estandar con ecosistema transformers, multilingue parcial |
| GPT-2 small | 124 M | 1024 tokens | MIT | Transformer clasico, ampliamente soportado en frameworks |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Modelo pequeno moderno con soporte en transformers |

La comparativa es orientativa: Mochi-20M es entre uno y dos ordenes de magnitud mas pequeno que las alternativas y su principal diferenciador es la ausencia de dependencias de frameworks, no el rendimiento. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de hobby y educativo: con ~23 M de parametros y un dataset escrito a mano, falla con frecuencia en temas no cubiertos por el entrenamiento.
- Riesgo alto de alucinacion: puede inventar respuestas con seguridad, dar definiciones falsas de terminos culturales o responder a preguntas no relacionadas.
- El razonamiento chain-of-thought puede ser incorrecto, igual que la respuesta final.
- Problemas de multiples pasos: funcionan en casos simples pero no son fiables; conviene verificar siempre el resultado.
- Solo ingles; las entradas superiores a 256 tokens no estan soportadas.
- Resultados variables entre ejecuciones por el muestreo aleatorio, salvo que se fije `--seed`.
- No apto para decisiones medicas, legales, financieras ni de alto riesgo.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas hacen que no sea adecuado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawly33/Mochi-20M
- Version Scratch del modelo: https://scratch.mit.edu/projects/1299699155/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
