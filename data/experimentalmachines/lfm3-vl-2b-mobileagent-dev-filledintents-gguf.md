# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-Dev-FilledIntents-GGUF es una compilación en formato GGUF del modelo experimental LFM3-VL-2B-MobileAgent-Dev-FilledIntents, publicado por el usuario experimentalmachines. Se trata de un ajuste fino de LiquidAI/LFM3-VL-2B, un modelo vision-language de aproximadamente 1.730 millones de parámetros, orientado específicamente a la actuación como agente de interfaz gráfica en dispositivos Android: recibe capturas de pantalla y objetivos en lenguaje natural, y produce acciones sobre la pantalla.

El modelo base pertenece a la familia LFM3-VL de Liquid AI y combina un codificador visual con un modelo de lenguaje de 2B parámetros. Este ajuste concreto se ha entrenado sobre demostraciones grabadas de interacción con teléfonos, con el objetivo de ejecutar tareas multi-paso (hasta 8 pasos de historial textual) a partir de una única captura por paso. La compilación GGUF incluye el modelo de lenguaje cuantizado a 4 bits (Q4_K_M) y un proyector visual separado en Q8_0, sin modificar respecto al original.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso emergente como es el de los agentes móviles basados en modelos pequeños y ejecutables localmente; por otro, advierte de que se trata de un modelo de desarrollo conservado únicamente para reproducibilidad, y que el propio autor desaconseja su uso en producción en favor de la versión principal LFM3-VL-2B-MobileAgent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (modelo base LFM3-VL-2B de Liquid AI); ajuste fino para agente GUI |
| Parámetros totales | 1.728.801.600 (dato real de safetensors del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de servicio recomendada por el autor) |
| Tipos de cuantización | Q4_K_M (modelo de lenguaje); Q8_0 (proyector visual mmproj) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 1,3 GB |
| Fecha de creación | 17 de noviembre de 2026 |
| Última actualización | 26 de noviembre de 2026 |
| Descargas | 195 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base LFM3-VL-2B de Liquid AI: un transformer multimodal que combina una torre visual (codificador de imágenes) con un modelo de lenguaje de aproximadamente 2B parámetros. En esta compilación GGUF, el modelo de lenguaje se cuantiza a Q4_K_M y se acompaña de un proyector visual independiente en Q8_0 (`mmproj-LFM3-VL-2B-Q8_0.gguf`), tomado sin cambios de LiquidAI/LFM3-VL-2B-GGUF, ya que el ajuste fino no modificó la torre visual.

El ajuste fino se realizó sobre demostraciones grabadas de interacción con teléfonos Android, con objetivos en inglés y una captura de pantalla por paso. El historial textual se limita a 8 pasos. El autor indica explícitamente que el modelo nunca interactuó con un teléfono real durante el entrenamiento. La conversión a GGUF se realizó con llama.cpp (commit `cd959bae9`), mediante `convert_hf_to_gguf.py` a F16 y posterior `llama-quantize Q4_K_M`. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Comprensión de capturas de pantalla de Android y generación de acciones sobre la interfaz (toques, escritura, desplazamientos).
- Ejecución de tareas multi-paso a partir de un objetivo en lenguaje natural, con historial textual de hasta 8 pasos.
- Formato conversacional y compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de razonamiento con formato deepseek en llama.cpp (`--reasoning-format deepseek`), que emplea etiquetas think.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte explícito de tool calling, function calling ni audio.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones a partir de capturas para validar flujos de aplicación en entornos de CI, siempre en modo supervisado y con cuentas de prueba.
- Investigación en agentes GUI: sirve como referencia reproducible para comparar estrategias de percepción-acción en móviles, dado que el autor publica harnesss de evaluación y resultados.
- Prototipado de asistentes de accesibilidad: podría explorarse la generación de instrucciones paso a paso sobre la pantalla para usuarios con dificultades motoras, sin ejecución autónoma.
- Generación de datasets sintéticos de trayectorias: el modelo puede proponer acciones que luego se filtran y revisan para ampliar corpus de entrenamiento de agentes móviles.
- Demostraciones educativas de modelos vision-language pequeños: su tamaño (1,3 GB en Q4_K_M) permite ejecutarlo en portátiles y mostrar el ciclo captura-decisión en clase o talleres.
- Evaluación comparativa de cuantizaciones: al incluir el proyector visual original y el LLM cuantizado, permite medir el impacto de Q4_K_M en tareas de percepción-acción frente al modelo en precisión completa.
- Reproducción de resultados de investigación: el autor conserva esta versión de desarrollo precisamente para reproducir las evaluaciones publicadas en su repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,3 GB; en Q4_K_M con contexto de 8192 tokens y proyector visual Q8_0, se estima un uso de VRAM en torno a 2-3 GB, aunque no se dispone de medición oficial.
- GPU recomendadas: no disponible; por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`, `-c 8192`, `--image-max-tokens 1024`, `--reasoning-format deepseek`, `-np 1` y `-ngl 99`, tal como indica el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-FilledIntents-GGUF (este) | ~1,73 B | 8192 | LFM Open License v1.0 | Hugging Face (GGUF) | Versión de desarrollo, no recomendada por el autor |
| LFM3-VL-2B-MobileAgent | no disponible | no disponible | LFM Open License v1.0 | Hugging Face | Versión principal recomendada por el autor |
| LiquidAI/LFM3-VL-2B | ~1,73 B | no disponible | LFM Open License v1.0 | Hugging Face | Modelo base sin ajuste para agente móvil |
| LiquidAI/LFM3-VL-2B-GGUF | ~1,73 B | no disponible | LFM Open License v1.0 | Hugging Face | Compilación GGUF oficial del base |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducibilidad y recomienda usar LFM3-VL-2B-MobileAgent en su lugar.
- Riesgo de seguridad: no debe dejarse actuar de forma autónoma en un teléfono con cuentas, mensajes o pagos reales.
- Idiomas: objetivos únicamente en inglés; no se documenta soporte de castellano.
- Contexto visual: una sola captura por paso y sin memoria más allá de los 8 pasos de historial textual.
- Entrenamiento limitado a demostraciones grabadas; nunca interactuó con un teléfono real durante el entrenamiento, lo que puede provocar fallos en entornos no vistos.
- Riesgo de alucinación en la interpretación de pantallas y en la selección de acciones.
- Licencia LFM Open License v1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia de código abierto estándar.
- Sin datos de benchmarks publicados en esta ficha, por lo que no se puede avalar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents-GGUF
- Modelo base del ajuste: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents
- Versión principal recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF oficial de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
