# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep

## Resumen

El modelo `semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep` es un artefacto de investigación publicado por el autor independiente dimitarpg13 dentro de la familia Fock-PARFLM (Potential-Aware Riemannian Field Language Model). No es un transformer: se trata de un modelo de lenguaje de tipo energy-based, con un potencial escalar aprendido \(V_\theta\) de mezcla de gaussianas anisotrópicas y regularización de acoplamiento en espacio de Fock, que genera texto sin mecanismo de atención y con memoria de inferencia constante.

El repositorio no contiene un modelo final entrenado, sino un barrido de diagnóstico compuesto por ocho checkpoints cortos de 3.000 pasos cada uno, correspondientes a ocho coeficientes de amortiguamiento candidatos \(\gamma \in \{0{,}05; 0{,}10; 0{,}15; 0{,}20; 0{,}25; 0{,}30; 0{,}40; 0{,}50\}\). La arquitectura se escala a dimensión oculta d=768 y L=16 capas, y se entrena sobre OpenWebText en inglés. El objetivo del barrido es seleccionar el valor de \(\gamma\) para un entrenamiento completo posterior de 100.000 pasos.

Su relevancia es metodológica más que de producto: explora si las trayectorias de estados ocultos de un modelo de lenguaje conservativo se aproximan a geodésicas de la métrica de Jacobi inducida por su propio potencial aprendido. El autor ha publicado una corrección explícita (26 de septiembre de 2026) en la que retira la lectura geométrica fuerte de los resultados: el residuo geodésico implementado no puede detectar geodésicas en este régimen, y los mínimos de perplejidad y de residuo coinciden en \(\gamma = 0{,}050\) como óptimo de frontera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM: modelo de lenguaje conservativo (energy-based) con potencial escalar \(V_\theta\) gaussiano anisotrópico, multicanal \(\xi\), condicionado por profundidad, sin atención |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE; el autor menciona enrutamiento disperso como etiqueta, sin cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (librería declarada: pytorch; repo de 21,6 GB con ocho checkpoints) |

## Arquitectura y entrenamiento

La arquitectura es un transformer alternativo basado en mecánica lagrangiana: en lugar de atención, el modelo define una dinámica sobre estados ocultos gobernada por un potencial escalar \(V_\theta\) con estructura de mezcla de gaussianas anisotrópicas, precisión de bajo rango, potencial acotado y gradiente analítico. Incorpora canales múltiples \(\xi\), registros virtuales, un canal inverso y regularización en espacio de Fock, con el objetivo declarado de "conservatividad controlada" y memoria constante durante la inferencia. El autor etiqueta el diseño como no-transformer, attention-free y con geometría riemanniana (geodésicas, métrica de Jacobi).

El entrenamiento se realizó sobre OpenWebText (split de validación para la evaluación), con ocho ejecuciones independientes de solo 3.000 pasos, una por valor de \(\gamma\). No se especifican en la información disponible el número total de tokens consumidos, la composición del dataset más allá de OpenWebText, ni si hubo RLHF, DPO o ajuste por instrucciones. El autor advierte explícitamente que estos checkpoints están "apenas entrenados" y que la geometría medida es próxima a la de la inicialización. La innovación técnica destacable es el diagnóstico de residuo geodésico amortiguado \(\bar{R}(\gamma)\), de forma cerrada y sin autodiferenciación a través de una métrica aprendida, aunque el propio autor documenta sus defectos: omite el término de reparametrización \(\frac{\nabla V \cdot \dot{x}}{E - V}\dot{x}\) y congela \(E\) en la capa 0.

## Capacidades

- Generación de texto en inglés mediante dinámica conservativa, sin atención.
- Modelado de lenguaje autoregresivo evaluado por perplejidad sobre OpenWebText.
- Inferencia con memoria constante, según la etiqueta `constant-memory-inference` del autor.
- Gradiente analítico del potencial, que permite cálculo cerrado de fuerzas y diagnóstico geométrico.
- Mecanismo de enrutamiento disperso (etiqueta `sparse-routing`), sin detalles publicados.
- Interpretabilidad estructural declarada: el potencial escalar acotado es inspeccionable por diseño.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, modo de razonamiento extendido ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el repositorio sirve como punto de partida reproducible para estudiar dinámicas lagrangianas en modelado de lenguaje, con ocho checkpoints comparables y un diagnóstico geométrico asociado.
- Estudio de modelos de energía y potenciales aprendidos: permite analizar cómo un potencial gaussiano anisotrópico condicionado por profundidad moldea las trayectorias de estados ocultos, útil en líneas de investigación sobre interpretabilidad mecanicista.
- Barridos de hiperparámetros con diagnósticos geométricos: el flujo de trabajo del autor (perplejidad más residuo \(\bar{R}\)) es replicable para seleccionar coeficientes de amortiguamiento en otros regímenes de escala.
- Reproducción de resultados y auditoría metodológica: la corrección publicada y el script de calibración permiten verificar afirmaciones sobre geodésicas y detectar artefactos de diagnóstico, un caso práctico de buenas prácticas en investigación.
- Docencia y formación en física de modelos generativos: los checkpoints cortos y el código de calibración sirven para ilustrar mecánica lagrangiana, métricas riemannianas y límites de los diagnósticos de forma cerrada.
- Base para un entrenamiento completo a d=768: el valor seleccionado (\(\gamma = 0{,}050\)) alimenta la ejecución posterior de 100.000 pasos, por lo que el artefacto es útil como inicialización o referencia de configuración.
- No es adecuado para despliegue en producción de atención al cliente, generación de código ni pipelines de agentes: la perplejidad de 327–393 y la ausencia de ajuste por instrucciones lo descartan para esos escenarios.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Condiciones |
|---|---|---|---|
| OpenWebText (validation) | Perplejidad | 326,97 | \(\gamma = 0{,}05\), mejor de 8 candidatos del barrido, 3.000 pasos, no verificado, no es un modelo totalmente entrenado |

El autor indica que el rango de perplejidad de los ocho checkpoints es de 327 a 393. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar en la información disponible. El diagnóstico de residuo geodésico \(\bar{R}\) varía entre 1,281 y 3,579, con los ocho checkpoints por encima del nulo, lo que el autor interpreta como ausencia de evidencia de trayectorias geodésicas en este régimen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (21,6 GB) incluye ocho checkpoints completos, no un único modelo; el número de parámetros no se publica, por lo que no puede derivarse una estimación fiable.
- GPU recomendadas: no disponible. Dado d=768 y L=16, es plausible que un solo checkpoint quepa en GPUs de consumo, pero el dato no está confirmado en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es PyTorch, y el código de referencia se distribuye en el repositorio GitHub del autor (`semsimula-paper`), incluyendo el script `geodesic_residual_calibration.py`.
- Latencia y throughput: no disponibles. La etiqueta `constant-memory-inference` sugiere memoria acotada, pero no se aportan cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm d768 gamma-sweep | no disponible | no disponible | PPL 326,97 en OpenWebText (3.000 pasos) | CC-BY-4.0 | Hugging Face, 20 descargas |
| semsimula-fock-parflm anisogaussian-vtheta (d=384, referencia del autor) | no disponible | no disponible | Barrido análogo a menor escala; óptimo interior de \(\gamma\) | CC-BY-4.0 | Hugging Face |
| Fock-PARFLM conservativo con integrador CfC+BAOAB (d=384, L=2, 32.500 pasos) | no disponible | no disponible | Deflexión geodésica de 0,0003 | no disponible | Referenciado en notas del autor |

No se dispone de comparación con transformers convencionales de tamaño equivalente porque el número de parámetros del modelo no se publica. Cualquier comparación de perplejidad con GPT-2 u otros modelos de referencia sería inválida: los checkpoints tienen 3.000 pasos y no están entrenados hasta convergencia.

## Limitaciones y advertencias

- No es un modelo final: son ocho checkpoints de 3.000 pasos, insuficientes para uso práctico; la perplejidad de 327–393 refleja un entrenamiento incipiente.
- La corrección del 26 de septiembre de 2026 retira la interpretación de las trayectorias como geodésicas: el residuo \(\bar{R}\) mide entre 1,281 y 3,579 y ningún checkpoint queda por debajo del nulo.
- El diagnóstico \(\gamma_{\text{geo}}\) (0,96–0,98) es un artefacto del propio diagnóstico, no una propiedad de los modelos; el autor lo confirma con una trayectoria geodésica conocida.
- Riesgo elevado de alucinación y de texto incoherente: no hay ajuste por instrucciones, RLHF ni DPO documentados.
- Cobertura limitada al inglés y a OpenWebText; no se documenta multilingüismo.
- Longitud de contexto no publicada, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser artefactos de investigación sin garantías de calidad, su uso en producción es desaconsejable.
- Sin cuantizaciones publicadas ni soporte documentado en motores de inferencia estándar; la integración requeriría código propio del autor.
- Los resultados de benchmarks no están verificados (`verified: false`) y provienen del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d768-gammasweep
- Modelo de referencia a d=384: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Barrido a d=384: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Repositorio del paper y notebooks: https://github.com/dimitarpg13/semsimula-paper
- Script de calibración del residuo geodésico: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas sobre experimentos geodésicos con CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
