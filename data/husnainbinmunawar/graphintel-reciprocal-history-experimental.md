# husnainbinmunawar/graphintel-reciprocal-history-experimental

## Resumen

GraphIntel reciprocal-history candidate es un modelo experimental de prediccion de enlaces en grafos de conocimiento temporales, desarrollado por el usuario de Hugging Face husnainbinmunawar. Se trata de un residuo (residual) entrenado sobre un modelo base temporal GraphIntel con conciencia de popularidad, congelado durante el experimento. El modelo anade seis caracteristicas causales de historial de aristas reciprocas, ajustadas sobre 66.783 aristas de entrenamiento del conjunto ICEWS14, y esta disenado especificamente para la tarea de prediccion de enlaces en el benchmark ICEWS14.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un componente de investigacion orientado a la prediccion de relaciones en grafos de conocimiento temporales. Su relevancia es acotada y estrictamente experimental: documenta una mejora marginal pero verificada sobre el modelo congelado de referencia, con un protocolo de evaluacion riguroso que mantiene intacto el conjunto de test de 8.848 aristas hasta la evaluacion final. El identificador del experimento es `graphintel-reciprocal-history-1796282991` y el checkpoint tiene SHA-256 `4eefa51e53283721d72bb6dfa8499ea4b5535c2d48e8a10e1c47d5604822ebfc`.

La seleccion del hiperparametro alpha se realizo unicamente sobre validacion, y tanto la verificacion fresca como la recarga remota con comprobacion de hash resultaron en PASS. El autor advierte explicitamente que se trata de un estudio acotado sobre ICEWS14 y no de una afirmacion de transferencia universal de relaciones reciprocas. El repositorio tiene un tamano de 0.0 GB, lo que sugiere que no incluye pesos redistribuidos o que estos son de muy pequeno tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Residuo sobre modelo temporal GraphIntel con conciencia de popularidad (no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre aristas de grafo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria pytorch; repositorio de 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un residuo experimental sobre un modelo base temporal GraphIntel con conciencia de popularidad, que permanece congelado. El residuo incorpora seis caracteristicas causales de historial de aristas reciprocas, ajustadas sobre 66.783 aristas de entrenamiento del conjunto ICEWS14. La seleccion del hiperparametro alpha se realizo exclusivamente sobre el conjunto de validacion, y el conjunto de test de 8.848 aristas se mantuvo sin tocar hasta la evaluacion final, lo que constituye una practica metodologica correcta para evitar fuga de informacion.

El entrenamiento se enmarca en la tarea de prediccion de enlaces en grafos de conocimiento temporales, donde el objetivo es predecir la entidad destino (o la relacion) de una arista dado su contexto temporal. Las seis caracteristicas reciprocas capturan informacion causal sobre interacciones previas en sentido inverso entre pares de entidades. No se dispone de informacion sobre el numero total de tokens (no aplica), la composicion del dataset mas alla de ICEWS14, ni sobre el uso de RLHF o DPO (tecnicas propias de modelos de lenguaje, no aplicables aqui).

## Capacidades

- Prediccion de enlaces en grafos de conocimiento temporales sobre el benchmark ICEWS14.
- Modelado de relaciones reciprocas mediante seis caracteristicas causales de historial de aristas.
- Evaluacion con negativos aleatorios, negativos emparejados y cortes de entidad fria en origen y destino.
- Analisis por cuartiles temporales.
- Verificacion de integridad mediante hash SHA-256 del checkpoint y recarga remota.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en prediccion de enlaces temporales: el modelo sirve como punto de partida reproducible para estudiar el efecto de caracteristicas reciprocas en grafos de conocimiento temporales, con protocolo y hashes documentados.
- Reproduccion de experimentos: dado que se incluyen hashes y protocolo de evaluacion, un investigador puede verificar los resultados reportados sobre ICEWS14 sin redistribuir los datos de origen.
- Linea base para ablaciones: el residuo sobre un modelo congelado permite aislar la contribucion de las seis caracteristicas reciprocas frente al modelo base de referencia.
- Evaluacion de robustez en entidades frias: los cortes source-cold y destination-cold documentados permiten analizar el comportamiento cuando la entidad de origen o destino no aparece en entrenamiento.
- Analisis temporal: los cuartiles temporales evaluados permiten estudiar si la mejora se mantiene estable a lo largo del tiempo en el grafo.
- Estudio metodologico de particion de datos: el diseno que mantiene el test intacto hasta la evaluacion final sirve como ejemplo de buenas practicas en experimentos de grafos temporales.

## Benchmarks y rendimiento

| Protocolo de test | AUC modelo congelado | AUC candidato |
|---|---:|---:|
| Negativos aleatorios, todos | 0.927931 | 0.932422 |

Los cortes source-cold y destination-cold resultaron exactamente no regresivos, al igual que los negativos emparejados y todos los cuartiles temporales. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio es de 0.0 GB y no se documentan pesos redistribuidos.
- GPU recomendadas: no disponible; al tratarse de un residuo sobre un modelo de grafo temporal, los requisitos dependen del modelo base GraphIntel, no documentado en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es pytorch).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | AUC en ICEWS14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graphintel-reciprocal-history-experimental | Residuo sobre GraphIntel temporal | no aplica | 0.932422 (negativos aleatorios) | apache-2.0 | Hugging Face |
| Modelo base GraphIntel congelado | Grafo temporal con conciencia de popularidad | no aplica | 0.927931 (negativos aleatorios) | no disponible | Referenciado en la model card |
| Otros modelos de prediccion de enlaces temporales | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas externas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estudio acotado exclusivamente al conjunto ICEWS14; el autor advierte explicitamente que no constituye una afirmacion de transferencia universal de relaciones reciprocas.
- Modelo experimental, no destinado a produccion.
- No es un modelo de lenguaje: no genera texto, codigo ni respuestas, y no soporta tool calling, agentes ni capacidades multilingues.
- Los datos de origen no se redistribuyen; solo se incluyen hashes y el protocolo de evaluacion.
- La mejora sobre el modelo congelado es marginal (AUC de 0.927931 a 0.932422 en negativos aleatorios), por lo que su impacto practico es limitado.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma aplicables, al no ser un modelo generativo.
- Licencia apache-2.0 permite uso comercial del artefacto, pero la ausencia de pesos redistribuidos y de datos de origen limita su reutilizacion directa.
- No se dispone de informacion sobre requisitos de hardware, cuantizacion ni despliegue, lo que dificulta su reproduccion sin acceso al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/graphintel-reciprocal-history-experimental
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
