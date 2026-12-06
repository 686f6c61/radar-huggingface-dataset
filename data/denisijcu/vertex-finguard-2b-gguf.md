# Denisijcu/vertex-finguard-2b-gguf

## Resumen

Vertex-FinGuard-2B es un modelo de lenguaje especializado en cumplimiento regulatorio financiero (RegTech) y triage de riesgos sobre reclamaciones del CFPB (Consumer Financial Protection Bureau). Lo desarrolla Vertex Coders LLC mediante un ajuste fino QLoRA sobre google/gemma-2-2b-it, y su propósito es transformar narrativas de quejas de consumidores en objetos JSON estrictos con puntuación de riesgo, marco legal federal aplicable (FCRA, FDCPA, EFTA/Reg E, TILA/RESPA, UDAAP), bandera de escalamiento al CCO y un protocolo de remediación de tres pasos.

La motivación principal es la privacidad: el modelo está pensado para ejecutarse íntegramente en local (6 GB de VRAM o incluso CPU) mediante LM Studio, Ollama o llama.cpp, de modo que las quejas de consumidores y los datos bancarios sensibles no salgan hacia APIs externas. Con 2.614.341.888 parámetros y una ventana de contexto heredada de Gemma 2, la distribución GGUF Q4_K_M ocupa 1,7 GB en el repositorio, lo que lo hace desplegable en hardware de consumo.

El modelo se publica bajo licencia Gemma y admite español e inglés. Es relevante ahora porque cubre un nicho concreto (automatización del triage de cumplimiento normativo) donde los modelos generalistas suelen fallar al producir salidas estructuradas y auditables, y porque demuestra un flujo de trabajo reproducible de ajuste fino ligero sobre una base pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino QLoRA |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 2) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | es, en |
| Licencia | Gemma |
| Formato de pesos | GGUF (repo de 1,7 GB); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2-2b-it, un transformer decoder-only de 2,6 mil millones de parámetros, y se ajusta mediante QLoRA con r=16 y lora_alpha=16 usando Unsloth sobre la variante cuantizada a 4 bits (unsloth/gemma-2-2b-it-bnb-4bit). El entrenamiento se realizó durante 2 épocas (250 pasos) en una GPU T4 de Kaggle.

El dataset de SFT consta de 1.000 quejas únicas sanitizadas del CFPB procedentes de 218 entidades financieras, con 162 casos marcados como respuesta no oportuna y un reparto de escalamiento de 334 verdaderos frente a 666 falsos. La cobertura regulatoria está balanceada entre FDCPA (251), FCRA (226), EFTA/Reg E (198), TILA/RESPA (170) y UDAAP (155). La salida se valida con Pydantic para forzar JSON estricto. No se documenta en la información disponible el uso de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto especializada en dominio financiero y regulatorio.
- Clasificación y triage de reclamaciones del CFPB con puntuación de riesgo numérica.
- Mapeo automático a marcos legales federales (FCRA, FDCPA, EFTA/Reg E, TILA/RESPA, UDAAP).
- Salida estructurada en JSON estricto validada con Pydantic.
- Generación de protocolos de remediación de tres pasos y bandera de escalamiento al CCO.
- Capacidades multilingües en español e inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Triage automatizado de quejas regulatorias: el modelo recibe la narrativa de una reclamación del CFPB y devuelve un JSON con riesgo, marco legal y escalamiento, integrándose en la cola de entrada de un equipo de cumplimiento.
- Cumplimiento con privacidad de datos: al ejecutarse en local con llama.cpp u Ollama, permite procesar narrativas con datos personales sin enviarlos a APIs externas, cumpliendo requisitos de confidencialidad bancaria.
- Enrutamiento de expedientes al oficial de cumplimiento (CCO): la bandera escalation_required permite priorizar automáticamente los casos de mayor riesgo dentro del flujo de trabajo del equipo legal.
- Generación de borradores de respuesta regulatoria: el protocolo de remediación de tres pasos sirve como plantilla para que analistas redacten respuestas dentro de la ventana regulatoria de 15 días.
- Auditoría y control de calidad: la salida estructurada y validada con Pydantic facilita el registro trazable de decisiones de triage para auditorías internas.
- Prototipado rápido en RegTech: con 1,7 GB y despliegue en 6 GB de VRAM o CPU, permite a equipos pequeños validar pipelines de cumplimiento sin infraestructura GPU dedicada.
- Análisis de patrones sistémicos: el campo de entidad y estado del JSON permite agregar reclamaciones por entidad financiera y detectar concentraciones de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para la cuantización Q4_K_M según el autor; ejecutable también en CPU.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; el autor cita Kaggle T4 para el entrenamiento.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más (por ejemplo, RTX 3060 y superiores).
- Opciones de despliegue: LM Studio, Ollama, llama.cpp; compatible con endpoints.
- Parámetros de inferencia recomendados: temperature 0.1, repeat penalty 1.15, max tokens 512, system prompt vacío (instrucciones inyectadas en el mensaje de usuario).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vertex-FinGuard-2B | 2.614.341.888 | no disponible | Cumplimiento financiero / CFPB | Gemma | GGUF en HF |
| google/gemma-2-2b-it | 2.614.341.888 | no disponible | Generalista | Gemma | HF |
| Modelos RegTech especializados comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento reducido (1.000 ejemplos) y solo 2 épocas, lo que limita la generalización fuera del dominio CFPB.
- Riesgo de alucinación en la asignación de marcos legales o en la puntuación de riesgo ante casos atípicos no representados en el dataset.
- Sesgo potencial derivado de la distribución del dataset (218 entidades, predominio de determinados productos y marcos regulatorios).
- Soporte limitado a español e inglés; no se documentan otros idiomas.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que deben revisarse antes de producción.
- La salida JSON requiere validación con Pydantic; no debe confiarse en el modelo sin comprobación programática.
- No se documentan benchmarks ni evaluaciones independientes, por lo que el rendimiento real en producción es incierto.
- No apto como sustituto de asesoramiento legal; las decisiones de cumplimiento deben ser revisadas por personal cualificado.

## Enlaces

- Hugging Face: https://huggingface.co/Denisijcu/vertex-finguard-2b-gguf
- Repositorio GitHub: Denisijcu/vertex-finguard
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Vertex Coders LLC: https://vertexcoders.com
