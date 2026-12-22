# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_77d1d963

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de la familia `qwen3`, publicado por el usuario `bisectgroup` en Hugging Face. Su propósito es la generación de moléculas representadas en formato SMILES, con una variante de tokenización "atomwise" y un tamaño de checkpoint muy reducido (473.024 parámetros de pesos completos según los metadatos del Hub). Está pensado como pieza de un pipeline de generación molecular más amplio, no como un modelo de chat o de propósito general.

El checkpoint se entrenó bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Para este checkpoint concreto, `d_model = 64`, lo que implica un multiplicador de lectura `logit_mult = 384 / 64 = 6`. Este detalle es crítico: cargar el modelo con `AutoModelForCausalLM` sin aplicar el escalado de logits produce temperaturas efectivas incorrectas y muestreo inválido. El autor indica explícitamente que debe cargarse mediante `load_novomolgen`, que instala el hook de escalado automáticamente.

La relevancia del modelo es acotada: se trata de un checkpoint experimental de investigación química, con muy pocas descargas (8) y sin likes, orientado a explorar generación molecular con modelos tipo Qwen3 a escalas muy pequeñas bajo muP. No hay información publicada sobre benchmarks, idiomas ni rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia `qwen3`), entrenado bajo muP con `d_base = 384` |
| Parametros totales | 473.024 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a SMILES, no a lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Datos adicionales: `d_model = 64`, `logit_mult = 384 / 64 = 6`. Tamaño del repositorio en el Hub: 0.0 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer decoder-only) pero a una escala muy reducida, con `d_model = 64`, y se entrena bajo maximal-update parameterization (muP) con anchura base de referencia `d_base = 384`. La particularidad de muP es que permite transferir hiperparámetros óptimos entre anchuras; como consecuencia, los logits de salida deben reescalarse por `384 / d_model` en tiempo de inferencia. En este checkpoint el factor es 6.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO u otras fases de ajuste, ni sobre innovaciones técnicas adicionales más allá del uso de muP y de la tokenización "atomwise" indicada en el nombre del checkpoint. El tag `smiles_atomwise` sugiere que el modelo opera sobre representaciones SMILES tokenizadas a nivel de átomo, pero no hay documentación técnica publicada en la información disponible.

## Capacidades

- Generación de texto en el dominio químico, concretamente cadenas SMILES que representan moléculas.
- Tokenización "atomwise" de SMILES (según el identificador del checkpoint).
- Compatible con la librería `transformers` y con `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`).
- No hay evidencia de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No hay evidencia de capacidades multilingües en lenguaje natural; el dominio es químico.
- No hay evidencia de capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Generación de candidatos moleculares en pipelines de descubrimiento de fármacos: el modelo puede muestrear cadenas SMILES como propuestas iniciales que después se filtran por propiedades fisicoquímicas y se validan con herramientas de quimioinformática (RDKit, etc.).
- Exploración de espacio químico en investigación académica: al ser un checkpoint de 473.024 parámetros, permite experimentar con muP y escalado de anchura en entornos de muy bajos recursos, comparando comportamiento entre `d_model` distintos.
- Generación condicionada por prefijos SMILES: al ser un modelo autoregresivo, puede completar fragmentos o esqueletos moleculares parciales para generar derivados.
- Prototipado de modelos de lenguaje químicos: sirve como punto de partida para fine-tuning sobre datasets específicos (por ejemplo, moléculas con actividad conocida) antes de escalar a modelos mayores.
- Evaluación de técnicas de parametrización (muP): el checkpoint es útil para reproducir experimentos sobre transferencia de hiperparámetros entre anchuras `d_model`.
- Integración en servicios de generación vía TGI: los tags `text-generation-inference` y `endpoints_compatible` indican que puede desplegarse detrás de una API compatible con endpoints de generación de texto, siempre que se aplique el escalado muP correcto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 473.024 parámetros, el modelo cabe holgadamente en cualquier GPU consumer (incluso en CPU), aunque el tamaño exacto del grafo y del tokenizador no está documentado.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en iGPU/CPU.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen` del repositorio `src.utils.runtime`), y `text-generation-inference` según los tags del Hub. No hay evidencia de soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

Advertencia de despliegue: no debe cargarse con `AutoModelForCausalLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model = 6`, o el muestreo será incorrecto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de lenguaje químico de generación molecular (por ejemplo, familias tipo ChemGPT o MolGen) no aparecen referenciados en la información disponible, por lo que no se puede establecer una comparativa rigurosa con parámetros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3_0_5m_smiles_atomwise | 473.024 | no disponible | apache-2.0 | Hugging Face (8 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación química: al ser un modelo de lenguaje sobre SMILES, puede generar cadenas sintácticamente válidas pero químicamente inválidas o inestables; es imprescindible validar con RDKit u otra herramienta antes de usar las moléculas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de generación, validez de SMILES ni diversidad molecular.
- Escalado muP obligatorio: cargar el modelo sin el hook de `load_novomolgen` produce logits con temperatura efectiva incorrecta (`logit_mult = 6` para `d_model = 64`).
- Sin información de contexto: se desconoce la longitud máxima de secuencia soportada.
- Sin información de idiomas ni de capacidades fuera del dominio químico.
- Licencia apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el autor no ofrece garantías sobre idoneidad para producción.
- Repositorio con muy poca tracción (8 descargas, 0 likes) y creado/actualizado en 2026-12-22 según los metadatos: se trata de un checkpoint experimental, no de un modelo validado en producción.
- El código de carga referenciado (`src/utils/runtime`) no está incluido en el repositorio del Hub según la información disponible; el usuario debe obtenerlo por su cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_77d1d963
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
