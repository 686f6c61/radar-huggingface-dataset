# experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly

## Resumen

LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly es un ajuste fino (LoRA SFT fusionado) del modelo multimodal LiquidAI/LFM2.5-VL-450M, desarrollado por ExperimentalMachines como agente de control de telefonos Android a partir de capturas de pantalla. Resuelve el problema de traducir un objetivo en lenguaje natural y el estado visual de la pantalla en una unica accion JSON ejecutable (click, scroll, input_text, etc.), con coordenadas normalizadas en una rejilla 0-1000. Es relevante como modelo de comparacion: se entreno con la misma receta y datos que el modelo principal de la linea LFM3-VL-2B para aislar el efecto del modelo base, y el propio autor lo marca como modelo de desarrollo no recomendado para uso real.

El modelo tiene 448.718.848 parametros (aproximadamente 450M) y un repositorio de 0,9 GB en formato safetensors, con un adaptador LoRA adicional incluido en `lora_adapter/`. Su pipeline es image-text-to-text y su unico idioma declarado es el ingles. La ventana de contexto no esta especificada en la informacion disponible.

La tesis del proyecto es que un modelo de 450M es demasiado pequeno para tareas telefonicas multi-paso con esta receta: obtiene 2 tareas resueltas de 116 en AndroidWorld (seed 30), frente a 0 del modelo base, y una precision de paso de 0,536 en nivel alto y 0,862 en nivel bajo en AndroidControl. El autor recomienda usar LFM3-VL-2B-MobileAgent en su lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-VL-450M, pipeline image-text-to-text) |
| Parametros totales | 448.718.848 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4-bit (version publicada aparte); el repositorio principal en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM2.5-VL-450M) |
| Formato de pesos | safetensors (modelo fusionado) + adaptador LoRA en `lora_adapter/`; GGUF 4-bit en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-VL-450M, un modelo vision-lenguaje de aproximadamente 450M parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 32, tasa de aprendizaje 1e-4 y una epoca: 1.875 pasos con lotes de 32 filas, sobre 48.000 filas de AndroidControl mas 12.000 filas de replay general de imagen-texto para preservar el conocimiento general del modelo base. El adaptador resultante se fusiono en los pesos publicados y se conserva ademas en `lora_adapter/`.

La innovacion practica no esta en la arquitectura sino en el formato de interaccion: cada paso recibe una captura de pantalla y un texto de usuario con el objetivo, el historial de los ultimos 8 pasos (como `n. <intent> -> <action JSON>` o `None`) y la pregunta "What is the next action?". La salida es una intencion corta entre etiquetas think seguida de una accion JSON compacta con coordenadas enteras en rejilla 0-1000. La decodificacion recomendada es con thinking activado y temperatura 0. El conjunto de acciones cubre click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status (complete o infeasible).

## Capacidades

- Generacion de acciones de control de interfaz Android a partir de una captura de pantalla y un objetivo en ingles.
- Razonamiento breve de intencion antes de la accion (modo thinking con etiquetas think) y emision de JSON compacto con coordenadas normalizadas 0-1000.
- Soporte de un conjunto cerrado de acciones de GUI: pulsacion, pulsacion larga, entrada de texto, desplazamiento en cuatro direcciones, apertura de aplicaciones, navegacion atras/inicio, enter de teclado, espera, respuesta a preguntas sobre la pantalla y marcado de estado de la tarea.
- Respuesta a preguntas sobre el contenido de la pantalla mediante la accion `answer`.
- Seguimiento de historial textual de hasta 8 pasos previos; sin memoria adicional.
- Capacidades generales de vision-lenguaje heredadas del modelo base, parcialmente preservadas mediante las filas de replay general.
- No se documenta soporte de tool calling generico ni de function calling fuera del esquema de acciones propio.

## Casos de uso

- Evaluacion comparativa de modelos base para agentes moviles: sirve como referencia de 450M frente a modelos de 2B en el mismo dataset y receta, permitiendo medir cuanto aporta el aumento de parametros en AndroidWorld y AndroidControl.
- Reproduccion de resultados de investigacion: al estar publicado con los pesos fusionados y el adaptador LoRA, permite reejecutar exactamente el entrenamiento y las evaluaciones descritas en el repositorio del proyecto.
- Prototipado rapido de pipelines de agente GUI en local: su tamano reducido permite iterar sobre el formateo de prompts, el historial de pasos y el parseo de acciones JSON en una GPU de consumo antes de pasar a un modelo mayor.
- Generacion de datos sinteticos de trayectorias: puede producir secuencias de acciones sobre capturas de AndroidControl para aumentar o filtrar datasets de entrenamiento de modelos mayores.
- Estudio de degradacion multimodal: util para analizar como un modelo de 450M pierde capacidades generales (MMStar 39,3%, MMLU 39,2%) tras un SFT centrado en una tarea estrecha.
- Despliegue en dispositivo o en hardware muy limitado: con la version GGUF 4-bit y un tiempo mediano de 1,14 s por paso en GPU Apple M5, es viable para demos de bajo coste y pruebas de latencia.
- Analisis de seguridad de agentes moviles: permite estudiar en un entorno controlado los modos de fallo (clics erroneos, finalizacion prematura) de un agente pequeno antes de autorizar acciones reales.

## Benchmarks y rendimiento

| Benchmark | LFM2.5-VL-450M AndroidControlOnly | Modelo base |
|---|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 2 | 0 |
| AndroidControl test, precision de paso nivel alto | 0,536 | no disponible |
| AndroidControl test, precision de paso nivel bajo | 0,862 | no disponible |
| Precision de finalizacion (terminal complete) | 0,561 | no disponible |
| MMStar | 39,3% | no disponible |
| MMLU | 39,2% | no disponible |
| Apple M5 GPU, segundos medianos por paso | 1,14 | 2,21 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 448,7M parametros; en bf16/fp16 requiere aproximadamente 0,9 GB solo para pesos, y en la version GGUF 4-bit alrededor de 0,3-0,5 GB, mas el coste del codificador visual y del procesador de imagen.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para la version cuantizada; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican para lotes grandes o evaluacion masiva.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en GPU integradas Apple M-series; el autor reporta 1,14 s medianos por paso en una Apple M5.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama mediante la version GGUF 4-bit publicada en repositorio separado, y servidores compatibles con endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput: un unico dato medido de 1,14 s por paso en Apple M5 con decodificacion a temperatura 0 y thinking activado; no hay datos de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly | 448,7M | no disponible | AndroidWorld 2/116; paso alto 0,536 | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent (recomendado por el autor) | no disponible (2B por nombre) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| LiquidAI/LFM2.5-VL-450M (base) | aproximadamente 450M | no disponible | AndroidWorld 0/116 | LFM Open License v1.0 | Hugging Face |

La comparacion principal que aporta el propio autor es frente al modelo base (2 tareas frente a 0 en AndroidWorld) y frente al modelo de 2B de la misma familia, que recomienda como sustituto. No se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo marca explicitamente como no recomendado y lo mantiene solo para reproducibilidad; el modelo principal del proyecto es LFM3-VL-2B-MobileAgent.
- Demasiado pequeno para tareas telefonicas multi-paso con esta receta: 2 de 116 tareas resueltas en AndroidWorld.
- Modelo de investigacion: no debe operar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Solo acepta objetivos en ingles y una captura de pantalla por paso.
- Memoria limitada a los 8 pasos previos en texto; no hay estado persistente ni memoria visual de pasos anteriores.
- Entrenado unicamente con demostraciones grabadas; nunca ha interactuado con un telefono real durante el entrenamiento, lo que aumenta el riesgo de acciones invalidas o alucinadas en pantallas no vistas.
- Riesgo de alucinacion en la intencion declarada y en las coordenadas de pulsacion; la temperatura 0 reduce la variabilidad pero no elimina el error.
- Capacidades generales degradadas por el SFT: MMStar 39,3% y MMLU 39,2%, lejos de un modelo de uso general.
- Licencia LFM Open License v1.0 heredada del modelo base: es necesario revisar sus terminos antes de cualquier uso comercial, ya que la model card la declara como "other" con nombre lfm1.0.
- No se documentan sesgos especificos; al entrenarse sobre AndroidControl, puede heredar los sesgos de idioma, tipo de aplicacion y resolucion de pantalla de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly
- Version GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Modelo recomendado de la familia: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-AndroidControl
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
