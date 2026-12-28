# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro del proyecto **SemSimula**, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la arquitectura transformer. Este modelo concreto es la primera variante (LN0) de un estudio de ablación sobre el uso de LayerNorm: en lugar de proyectar el estado sobre la esfera de norma √d en cada capa (como hace el modelo base SR2-NP-L8), solo aplica esa proyección en la capa 0 y antes de la cabeza de lectura.

El modelo tiene 76.594.057 parámetros, 8 capas y está entrenado desde cero sobre OpenWebText con 532.480.000 tokens. Su perplexity de validación estabilizada es 50,09, un 1,7 % peor que el modelo base con proyección en todas las capas (49,27) y un 13,7 % peor que un GPT-2 FF14 equivalente en parámetros (44,07).

Su relevancia es exclusivamente científica: sirve para cuantificar el efecto de eliminar el paso de normalización por capa en un modelo de campo potencial escalar, con hiperparámetros, datos y presupuesto de tokens idénticos a los del modelo de referencia, lo que permite aislar la contribución de ese mecanismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer (sin bloque de atención), con dinámica de mecánica lagrangiana, potencial gaussiano anisotrópico, integración CfC y BAOAB, espacio de Fock, geometría riemanniana con métrica de Jacobi y transporte geodésico |
| Parametros totales | 76.594.057 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los entrenamientos y evaluaciones usan bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; no se indica formato de fichero concreto, repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación (Gen 3) de la familia SemSimula. A diferencia de un transformer, no contiene bloques de atención ni pares de fuerza (`no-pair-force`): el estado se evoluciona como un sistema dinámico conservativo bajo un potencial escalar y un campo multi-canal ξ, usando un integrador de tipo BAOAB con fricción γ = 0,1. El estado se gestiona en un espacio de Fock y la dinámica se formula sobre una variedad riemanniana con métrica de Jacobi y geodésicas. El modelo se entrenó con gradientes activos por paso (`live-gradients`) y sin normalización en todas las capas: solo la capa 0 proyecta el estado a la esfera centrada de radio √d (LayerNorm sin gain ni bias, equivalente a una proyección geométrica sin parámetros), y la misma LayerNorm se aplica al estado final antes de la cabeza de salida. La velocidad nunca se proyecta.

El entrenamiento usó exactamente 532.480.000 tokens de `Skylion007/openwebtext` (32.500 pasos, batch de 32 y bloque de 512), el mismo corpus, tokenizador, semilla, calendario de aprendizaje y lotes que los otros brazos de la escalera (`ladder study`), con presupuesto de tokens emparejado (`matched-token-budget`) y experimento preregistrado. No se indica el uso de RLHF, DPO ni ajuste por instrucciones. La medición de diagnóstico registrada por el autor (Cell 6) muestra que sin proyección en las capas 1 a 7 la norma del estado centrado sobre √d crece capa a capa (1,01 en la capa 1 en el paso 2.500; 1,34 en la capa 7), pero permanece acotada en lugar de divergir.

## Capacidades

- Generación de texto autorregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje y estimación de probabilidad (perplexity).
- No dispone de razonamiento explícito, modo de pensamiento, matemáticas avanzadas ni capacidades de agente verificadas.
- No tiene soporte de tool calling, function calling ni uso multi-turno estructurado (no disponible).
- Sin capacidades de visión ni audio.
- Diseñado como objeto de estudio de mecanismos de normalización y conservación de energía, no como asistente de uso general.
- Variantes asociadas de la misma serie admiten profundidad variable (ramificación KB, con 4 a 28 pasos sobre las capas 1 a 7).

## Casos de uso

- **Investigación sobre normalización en redes no transformer**: comparar la curva de perplexity de LN0 frente a SR2-NP-L8 permite cuantificar cuántos nats cuesta eliminar la proyección por capa (media de 0,019 nats a partir del paso 2.500).
- **Ablación de mecanismos controlada**: al compartir datos, semilla, lotes y calendario con el modelo base, sirve como brazo de control en experimentos preregistrados sin necesidad de reentrenar la referencia.
- **Estudio de estabilidad de la dinámica**: las métricas del estado (norma mediana por capa tras cada paso) permiten validar si una formulación conservativa se mantiene acotada sin proyección explícita.
- **Banco de pruebas para modelos basados en energía**: útil para investigadores que desarrollen integradores BAOAB, campos de potencial o dinámica riemanniana y quieran comprobar su comportamiento frente a un baseline con métricas idénticas.
- **Formación y docencia**: ejemplo reproducible de arquitectura lagrangiana para modelos de lenguaje, con un repositorio de 0,9 GB y dependencia solo de PyTorch.
- **Punto de partida para pantallas de profundidad variable**: la ramificación KB sobre este modelo permite evaluar el coarsening del número de pasos (4 a 28) sin reentrenar desde cero.
- **Evaluación de escalado con presupuesto fijo**: como todos los modelos de la escalera consumen 532,48 M de tokens, sirve para comparar formulaciones alternativas bajo un presupuesto de cómputo igualado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente) sobre OpenWebText, split de validación:

| Modelo | Capas | Parámetros | Perplexity estabilizada | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| **Este modelo (SR2-NP-L8-LN0)** | 8 | 76.594.057 | **50,09** | — |
| SR2-NP-L8 (proyección en todas las capas) | 8 | 76.594.057 | 49,27 | +1,7 % |
| SR2-NP | 2 | 76.434.307 | 58,51 | −14,4 % |
| GPT-2 FF14 emparejado (misma anchura, profundidad y parámetros) | 8 | 76.614.144 | 44,07 | +13,7 % |

Notas del autor: la métrica estabilizada es la media de las tres últimas evaluaciones (50,06 / 50,23 / 49,98). El mejor valor registrado fue 48,23 en el paso 31.000 (SR2-NP-L8: 47,43), pero el autor indica que ese lote de evaluación resultó fácil para toda la escalera y usa los valores estabilizados como comparación. Evolución de la brecha frente a SR2-NP-L8: −0,007 nats en el paso 500, +0,017 en el paso 5.000, +0,025 en el paso 15.000 y +0,015 en el paso 30.000; media de +0,019 nats (desviación estándar 0,005) sobre las 61 evaluaciones desde el paso 2.500.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 76,6 M de parámetros, en FP32 serían unos 307 MB de pesos y en FP16 unos 153 MB, sin contar el estado de activaciones ni el overhead de runtime.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos ~1 GB de VRAM disponible debería poder alojar los pesos en FP32.
- Compatibilidad con GPU de consumo: previsiblemente compatible con cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.), aunque el repositorio no publica requisitos ni tiempos medidos.
- Opciones de despliegue: la model card solo declara PyTorch (`library_name: pytorch`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF; al ser una arquitectura personalizada sin bloque de atención, el soporte en esos motores no está garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Perplexity OWT val. | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Este modelo (SR2-NP-L8-LN0) | 76,59 M | 8 | no disponible (bloques de 512) | 50,09 | CC BY 4.0 | Hugging Face (290 descargas, 0 likes) |
| SR2-NP-L8 | 76,59 M | 8 | no disponible | 49,27 | CC BY 4.0 | Hugging Face |
| SR2-NP | 76,43 M | 2 | no disponible | 58,51 | no disponible | Hugging Face |
| GPT-2 FF14 emparejado | 76,61 M | 8 | no disponible | 44,07 | no disponible | Hugging Face |
| GPT-2 (124 M, referencia ampliamente conocida) | 124 M | 12 | 1.024 | no disponible en esta información | MIT (según distribución pública original) | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación con 0 likes y 290 descargas; no se ha sometido a una evaluación independiente. El único resultado (perplexity 50,09) está marcado como `verified: false`.
- La calidad en generación de texto abierto no se documenta: no hay muestras, evaluaciones HumanEval, MMLU ni GSM8K.
- Con 532 M de tokens de entrenamiento y 76,6 M de parámetros, el comportamiento esperable es el de un modelo de lenguaje experimental; el GPT-2 emparejado de la propia escala obtiene 13,7 % mejor perplexity.
- Solo inglés; sin datos sobre multilingüismo.
- No se indica ningún tipo de ajuste por instrucciones, filtrado de toxicidad, RLHF o DPO, por lo que puede reproducir sesgos del corpus OpenWebText y no sigue instrucciones de forma fiable.
- Riesgo de alucinación no evaluado; sin datos sobre coherencia a largo plazo.
- Al no haber bloque de atención ni formato estándar, la integración en infraestructuras habituales (vLLM, llama.cpp, TGI) puede requerir código propio.
- La licencia CC BY 4.0 exige atribución; no se documentan restricciones adicionales para uso comercial.
- El estado del modelo no queda sobre la esfera en las capas 1 a 7 si no se proyecta; el autor documenta que la norma permanece acotada, pero el comportamiento a mayor profundidad o con más tokens no está verificado.
- Los resultados de la escalera proceden de un mismo proyecto y comparten datos, tokenizador y lotes; no son comparables con benchmarks estándar sin el mismo protocolo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Modelo base SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Modelo SR2-NP (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Ramificación de profundidad KB: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Colección Gen 3 (gradientes activos CfC BAOAB): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 (profundidad variable): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
