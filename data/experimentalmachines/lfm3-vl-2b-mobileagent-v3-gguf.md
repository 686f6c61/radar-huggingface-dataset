# experimentalmachines/LFM3-VL-2B-MobileAgent-v3-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-v3-GGUF es una compilación en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la actuación autónoma sobre interfaces de Android a partir de capturas de pantalla. Lo desarrolla el colectivo ExperimentalMachines y resuelve un problema concreto: convertir un modelo visión-lenguaje pequeño (1.728.801.600 parámetros) en un agente GUI que recibe una captura y un objetivo en inglés y emite la siguiente acción sobre el teléfono. El artefacto es la versión "phone format" para llama.cpp, es decir, los ficheros exactos sobre los que se ejecutaron las evaluaciones del proyecto.

La relevancia es doble. Por un lado, demuestra que un modelo de menos de 2.000 millones de parámetros puede cuantizarse a Q4_K_M y ejecutarse en un dispositivo móvil, lo que abre la puerta a agentes locales sin depender de la nube. Por otro, su estado es explícitamente de desarrollo: el autor lo conserva solo para reproducibilidad y recomienda usar LFM3-VL-2B-MobileAgent en su lugar. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

La arquitectura subyacente es la de LFM3-VL-2B de Liquid AI, un transformer visión-lenguaje con torre visual separada que el ajuste fino no modificó; el proyector multimodal es idéntico al original. El contexto de servicio documentado es de 8192 tokens con un máximo de 1024 tokens de imagen por captura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (base LFM3-VL-2B de Liquid AI) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de servicio documentada) |
| Tipos de cuantización | Q4_K_M (modelo de lenguaje); Q8_0 (proyector visual mmproj) |
| Idiomas soportados | inglés |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B de Liquid AI, un transformer multimodal que combina un codificador visual con un modelo de lenguaje y un proyector que alinea ambos espacios. En este ajuste fino solo se entrenó la parte de lenguaje: el proyector visual mmproj-LFM3-VL-2B-Q8_0.gguf se mantiene sin cambios respecto al modelo original, lo que confirma que la torre visual no se tocó durante el post-entrenamiento.

El entrenamiento se realizó exclusivamente sobre demostraciones grabadas de interacción con Android; el modelo nunca ha interactuado con un teléfono real durante el proceso. El objetivo es que, dada una captura de pantalla y una meta en inglés, el modelo genere la siguiente acción del agente. La conversión a GGUF se hizo con llama.cpp en el commit cd959bae9, mediante convert_hf_to_gguf.py a F16 y posterior cuantización Q4_K_M con llama-quantize. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

La configuración de referencia para evaluación usa llama-server con -c 8192, --image-max-tokens 1024, --reasoning-format deepseek, -np 1 y -ngl 99, lo que indica que el modelo emplea etiquetas think para el razonamiento y que fue evaluado con una sola petición paralela y todas las capas descargadas en GPU.

## Capacidades

- Comprensión de capturas de pantalla de Android y generación de la siguiente acción del agente (image-text-to-text).
- Actuación GUI guiada por objetivos en inglés, un paso por captura.
- Razonamiento intermedio con etiquetas think, activable mediante --reasoning-format deepseek en llama.cpp.
- Gestión de un historial de texto de hasta 8 pasos para dar continuidad a la tarea.
- No soporta tool calling ni function calling según la información disponible.
- No soporta audio ni vídeo en esta variante (la base LFM3-VL-2B sí documenta muestreo de vídeo, pero esta compilación se orienta a capturas estáticas).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede recibir capturas de la app bajo prueba y emitir la siguiente acción esperada, integrándose en un arnés de pruebas que valide flujos de UI de forma reproducible.
- Investigación en agentes GUI: sirve como referencia base para comparar estrategias de razonamiento visual en un modelo de menos de 2.000 millones de parámetros, con resultados reproducibles gracias a los ficheros GGUF exactos usados en las evaluaciones.
- Generación de datos sintéticos de interacción: a partir de capturas reales, el modelo puede proponer secuencias de acciones que luego se filtran y se usan para ampliar datasets de entrenamiento de agentes móviles.
- Asistencia local en el dispositivo: al cuantizarse a Q4_K_M, permite prototipos de agente que corren en el propio teléfono sin enviar capturas a la nube, útil en escenarios de privacidad.
- Evaluación comparativa de modelos pequeños: su tamaño y formato permiten medirlo frente a otros agentes de 2B en tareas de seguimiento de instrucciones visuales, con un coste de hardware bajo.
- Docencia y divulgación: ilustra de forma práctica el pipeline completo de un agente móvil (captura, razonamiento, acción) con un modelo abierto y ejecutable en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo de lenguaje en Q4_K_M ocupa aproximadamente 1 GB y el proyector visual Q8_0 unos pocos cientos de MB; el repo completo pesa 1,3 GB.
- Cabe en GPUs de consumo con al menos 4 GB de VRAM; con -ngl 99 se descargan todas las capas.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 o superiores; también A100 y H100 para despliegues de mayor concurrencia.
- Despliegue mediante llama.cpp (llama-server), que es el runtime documentado; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Configuración de referencia: -c 8192, --image-max-tokens 1024, -np 1, -ngl 99.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v3-GGUF | 1.728.801.600 | 8192 | GGUF | LFM Open License v1.0 | Desarrollo, no recomendado |
| LFM3-VL-2B-MobileAgent (recomendado por el autor) | no disponible | no disponible | no disponible | LFM Open License v1.0 | Versión principal |
| LFM3-VL-2B-MobileAgent-v4.1-GGUF | ~2B | no disponible | GGUF | LFM Open License v1.0 | Versión posterior |
| LiquidAI/LFM3-VL-2B (base) | ~2B | no disponible | safetensors / GGUF | LFM Open License v1.0 | Modelo generalista |

## Limitaciones y advertencias

- Modelo de investigación: el autor advierte explícitamente de que no debe dejarse actuar sin supervisión en un teléfono con cuentas, mensajes o pagos reales.
- Solo acepta objetivos en inglés y una única captura por paso; no mantiene memoria más allá del historial de texto de 8 pasos.
- Entrenado únicamente con demostraciones grabadas; nunca interactuó con un dispositivo real durante el entrenamiento, lo que puede provocar un comportamiento frágil ante estados de UI no vistos.
- Riesgo de alucinación en la interpretación de capturas y en la elección de acciones; requiere validación externa antes de ejecutar cualquier acción.
- Licencia LFM Open License v1.0 con posibles restricciones para uso comercial; conviene revisar el fichero LICENSE antes de desplegarlo.
- Estado de desarrollo: el autor recomienda usar LFM3-VL-2B-MobileAgent en lugar de esta compilación.
- Soporte limitado a inglés, lo que excluye su uso directo en castellano sin adaptación.
- Sin datos públicos de benchmarks que permitan estimar su fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v3-GGUF
- Modelo base del ajuste fino: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents
- Versión recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Versión posterior v4.1: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.1-GGUF
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Documentación de LFM3-VL-2B: https://docs.liquid.ai/lfm/models/lfm3-vl-2b
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Colección LFM3 Mobile Agent: https://huggingface.co/collections/experimentalmachines/lfm3-mobile-agent
- Releases del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent/releases
